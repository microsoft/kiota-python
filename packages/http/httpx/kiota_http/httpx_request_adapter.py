"""HTTPX client request adapter."""
from __future__ import annotations

import re
import warnings
from datetime import date, datetime, time, timedelta
from typing import Any, Optional, TypeVar, Union
from urllib import parse

from kiota_abstractions.api_client_builder import (
    enable_backing_store_for_parse_node_factory,
    enable_backing_store_for_serialization_writer_factory,
)
from kiota_abstractions.api_error import APIError
from kiota_abstractions.authentication import AuthenticationProvider
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import PrimitiveType, RequestAdapter, ResponseType
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.serialization import (
    Parsable,
    ParsableFactory,
    ParseNode,
    ParseNodeFactory,
    ParseNodeFactoryRegistry,
    SerializationWriterFactory,
    SerializationWriterFactoryRegistry,
)
from kiota_abstractions.store import BackingStoreFactory, BackingStoreFactorySingleton
from opentelemetry import trace
from opentelemetry.semconv.attributes.http_attributes import (
    HTTP_REQUEST_METHOD,
    HTTP_RESPONSE_STATUS_CODE,
)
from opentelemetry.semconv.attributes.network_attributes import NETWORK_PROTOCOL_NAME
from opentelemetry.semconv.attributes.server_attributes import SERVER_ADDRESS
from opentelemetry.semconv.attributes.url_attributes import URL_FULL, URL_SCHEME

import httpx
from kiota_http._exceptions import (
    BackingStoreError,
    DeserializationError,
    RequestError,
    ResponseError,
)
from kiota_http.middleware.parameters_name_decoding_handler import ParametersNameDecodingHandler

from ._version import VERSION
from .kiota_client_factory import KiotaClientFactory
from .middleware import REQUEST_OPTIONS_KEY, ParametersNameDecodingHandler
from .middleware.async_kiota_transport import CLAIMS_REPLAY_KEY, RESPONSE_REQUEST_URL_KEY
from .middleware.middleware import (
    CLAIMS_REPLAY_INSPECTION_KEY,
    RESPONSE_REQUEST_KEY,
    _is_native_transport,
)
from .middleware.options import ParametersNameDecodingHandlerOption, ResponseHandlerOption
from .observability_options import ObservabilityOptions

ModelType = TypeVar("ModelType", bound=Parsable)

AUTHENTICATE_CHALLENGED_EVENT_KEY = "com.microsoft.kiota.authenticate_challenge_received"
RESPONSE_HANDLER_EVENT_INVOKED_KEY = "response_handler_invoked"
ERROR_MAPPING_FOUND_KEY = "com.microsoft.kiota.error.mapping_found"
ERROR_BODY_FOUND_KEY = "com.microsoft.kiota.error.body_found"
DESERIALIZED_MODEL_NAME_KEY = "com.microsoft.kiota.response.type"
REQUEST_IS_NULL = RequestError("Request info cannot be null")

tracer = trace.get_tracer(ObservabilityOptions.get_tracer_instrumentation_name(), VERSION)


class HttpxRequestAdapter(RequestAdapter[httpx.Request]):
    CLAIMS_KEY = "claims"
    BEARER_AUTHENTICATION_SCHEME = "Bearer"
    RESPONSE_AUTH_HEADER = "WWW-Authenticate"

    # pylint: disable=too-many-positional-arguments
    def __init__(
        self,
        authentication_provider: AuthenticationProvider,
        parse_node_factory: Optional[ParseNodeFactory] = None,
        serialization_writer_factory: Optional[SerializationWriterFactory] = None,
        http_client: Optional[httpx.AsyncClient] = None,
        base_url: Optional[str] = None,
        observability_options: Optional[ObservabilityOptions] = None,
    ) -> None:
        if not authentication_provider:
            raise TypeError("Authentication provider cannot be null")
        self._authentication_provider = authentication_provider
        if not parse_node_factory:
            parse_node_factory = ParseNodeFactoryRegistry()
        self._parse_node_factory = parse_node_factory
        if not serialization_writer_factory:
            serialization_writer_factory = SerializationWriterFactoryRegistry()
        self._serialization_writer_factory = serialization_writer_factory
        if not http_client:
            http_client = KiotaClientFactory.create_with_default_middleware()
        self._http_client: httpx.AsyncClient = http_client
        if base_url is not None:
            warnings.warn(
                "The base_url argument is deprecated. "
                "Set base_url on the http_client or on the request adapter instead.",
                DeprecationWarning,
                stacklevel=2
            )
        if not base_url:
            base_url = str(http_client.base_url) if http_client.base_url is not None else ""
        self._base_url: str = base_url
        if not observability_options:
            observability_options = ObservabilityOptions()
        self.observability_options = observability_options

    @property
    def base_url(self) -> str:
        """Gets the base url for every request

        Returns:
            str: The base url
        """
        base_url = self._base_url or str(
            self._http_client.base_url
        ) if self._http_client.base_url is not None else ""
        return base_url.rstrip("/")

    @base_url.setter
    def base_url(self, value: str) -> None:
        """Sets the base url for every request

        Args:
            value (str): The new base url
        """
        if value:
            self._base_url = value

    def get_serialization_writer_factory(self) -> SerializationWriterFactory:
        """Gets the serialization writer factory currently in use for the HTTP core service.
        Returns:
            SerializationWriterFactory: the serialization writer factory currently in use for the
            HTTP core service.
        """
        return self._serialization_writer_factory

    def get_response_content_type(self, response: httpx.Response) -> Optional[str]:
        header = response.headers.get("content-type")
        if not header:
            return None
        segments = header.lower().split(";")
        if not segments:
            return None
        return segments[0].strip() or None

    def start_tracing_span(self, request_info: RequestInformation, method: str) -> trace.Span:
        """Creates an Opentelemetry tracer and starts the parent span.

        Args:
            request_info(RequestInformation): the request object.
            method(str): name of the invoker.

        Returns:
            The parent span.
        """

        uri_template = (request_info.url_template if request_info.url_template else "UNKNOWN")
        characters_to_decode_for_uri_template = ['$', '.', '-', '~']
        decoded_uri_template = ParametersNameDecodingHandler().decode_uri_encoded_string(
            uri_template, characters_to_decode_for_uri_template
        )
        parent_span_name = f"{method} - {decoded_uri_template}"

        span = tracer.start_span(parent_span_name)
        return span

    def _start_local_tracing_span(self, name: str, parent_span: trace.Span) -> trace.Span:
        """Helper function to start a span locally with the parent context."""
        _context = trace.set_span_in_context(parent_span)
        span = tracer.start_span(name, context=_context)
        return span

    async def send_async(
        self,
        request_info: RequestInformation,
        parsable_factory: ParsableFactory[ModelType],
        error_map: Optional[dict[str, type[ParsableFactory]]],
    ) -> Optional[ModelType]:
        """Excutes the HTTP request specified by the given RequestInformation and returns the
        deserialized response model.
        Args:
            request_info (RequestInformation): the request info to execute.
            parsable_factory (ParsableFactory): the class of the response model
            to deserialize the response into.
            error_map (dict[str, type[ParsableFactory]]): the error dict to use in
            case of a failed request.

        Returns:
            ModelType: the deserialized response model.
        """
        parent_span = self.start_tracing_span(request_info, "send_async")
        try:
            if not request_info:
                parent_span.record_exception(REQUEST_IS_NULL)
                raise REQUEST_IS_NULL

            response = await self.get_http_response_message(request_info, parent_span)

            response_handler = self.get_response_handler(request_info)
            if response_handler:
                parent_span.add_event(RESPONSE_HANDLER_EVENT_INVOKED_KEY)
                handled: Optional[ModelType] = await response_handler.handle_response_async(
                    response, error_map
                )
                return handled

            await self.throw_failed_responses(response, error_map, parent_span, parent_span)
            if self._should_return_none(response):
                return None
            root_node = await self.get_root_parse_node(response, parent_span, parent_span)
            if root_node is None:
                return None
            _deserialized_span = self._start_local_tracing_span("get_object_value", parent_span)
            try:
                value = root_node.get_object_value(parsable_factory)
                parent_span.set_attribute(DESERIALIZED_MODEL_NAME_KEY, value.__class__.__name__)
            finally:
                _deserialized_span.end()
            return value
        finally:
            parent_span.end()

    async def send_collection_async(
        self,
        request_info: RequestInformation,
        parsable_factory: ParsableFactory[ModelType],
        error_map: Optional[dict[str, type[ParsableFactory]]],
    ) -> Optional[list[ModelType]]:
        """Excutes the HTTP request specified by the given RequestInformation and returns the
        deserialized response model collection.
        Args:
            request_info (RequestInformation): the request info to execute.
            parsable_factory (ParsableFactory): the class of the response model
            to deserialize the response into.
            error_map (dict[str, type[ParsableFactory]]): the error dict to use in
            case of a failed request.

        Returns:
            ModelType: the deserialized response model collection.
        """
        parent_span = self.start_tracing_span(request_info, "send_collection_async")
        try:
            if not request_info:
                parent_span.record_exception(REQUEST_IS_NULL)
                raise REQUEST_IS_NULL
            response = await self.get_http_response_message(request_info, parent_span)
            response_handler = self.get_response_handler(request_info)
            if response_handler:
                parent_span.add_event(RESPONSE_HANDLER_EVENT_INVOKED_KEY)
                handled: Optional[
                    list[ModelType]
                ] = await response_handler.handle_response_async(response, error_map)
                return handled

            await self.throw_failed_responses(response, error_map, parent_span, parent_span)
            if self._should_return_none(response):
                return None

            _deserialized_span = self._start_local_tracing_span(
                "get_collection_of_object_values", parent_span
            )
            try:
                root_node = await self.get_root_parse_node(response, parent_span, parent_span)
                if root_node:
                    result: Optional[
                        list[ModelType]
                    ] = root_node.get_collection_of_object_values(parsable_factory)
                    parent_span.set_attribute(
                        DESERIALIZED_MODEL_NAME_KEY, result.__class__.__name__
                    )
                    return result
                return None
            finally:
                _deserialized_span.end()
        finally:
            parent_span.end()

    async def send_collection_of_primitive_async(
        self,
        request_info: RequestInformation,
        response_type: type[PrimitiveType],
        error_map: Optional[dict[str, type[ParsableFactory]]],
    ) -> Optional[list[PrimitiveType]]:
        """Excutes the HTTP request specified by the given RequestInformation and returns the
        deserialized response model collection.
        Args:
            request_info (RequestInformation): the request info to execute.
            response_type (PrimitiveType): the class of the response model
            to deserialize the response into.
            error_map (dict[str, type[ParsableFactory]]): the error dict to use in
            case of a failed request.

        Returns:
            Optional[list[PrimitiveType]]: The deserialized primitive type collection.
        """
        parent_span = self.start_tracing_span(request_info, "send_collection_of_primitive_async")
        try:
            if not request_info:
                parent_span.record_exception(REQUEST_IS_NULL)
                raise REQUEST_IS_NULL

            response = await self.get_http_response_message(request_info, parent_span)
            response_handler = self.get_response_handler(request_info)
            if response_handler:
                parent_span.add_event(RESPONSE_HANDLER_EVENT_INVOKED_KEY)
                handled: Optional[
                    list[PrimitiveType]
                ] = await response_handler.handle_response_async(response, error_map)
                return handled

            await self.throw_failed_responses(response, error_map, parent_span, parent_span)
            if self._should_return_none(response):
                return None

            _deserialized_span = self._start_local_tracing_span(
                "get_collection_of_primitive_values", parent_span
            )
            try:
                root_node = await self.get_root_parse_node(response, parent_span, parent_span)
                if root_node:
                    values = root_node.get_collection_of_primitive_values(response_type)
                    parent_span.set_attribute(
                        DESERIALIZED_MODEL_NAME_KEY, values.__class__.__name__
                    )
                    return values
                return None
            finally:
                _deserialized_span.end()
        finally:
            parent_span.end()

    async def send_primitive_async(  # pylint: disable=too-many-branches
        self,
        request_info: RequestInformation,
        response_type: str,
        error_map: Optional[dict[str, type[ParsableFactory]]],
    ) -> Optional[ResponseType]:
        """Excutes the HTTP request specified by the given RequestInformation and returns the
        deserialized primitive response model.
        Args:
            request_info (RequestInformation): the request info to execute.
            response_type (str): the class name of the response model to deserialize the
            response into.
            error_map (dict[str, type[ParsableFactory]]): the error dict to use in case
            of a failed request.

        Returns:
            Optional[ResponseType]: the deserialized primitive response model.
        """
        parent_span = self.start_tracing_span(request_info, "send_primitive_async")
        try:
            if not request_info:
                parent_span.record_exception(REQUEST_IS_NULL)
                raise REQUEST_IS_NULL

            response = await self.get_http_response_message(request_info, parent_span)

            response_handler = self.get_response_handler(request_info)
            if response_handler:
                parent_span.add_event(RESPONSE_HANDLER_EVENT_INVOKED_KEY)
                handled: Optional[ResponseType] = await response_handler.handle_response_async(
                    response, error_map
                )
                return handled

            await self.throw_failed_responses(response, error_map, parent_span, parent_span)
            if self._should_return_none(response):
                return None

            if response_type == "bytes":
                return response.content  # type: ignore
            _deserialized_span = self._start_local_tracing_span("get_root_parse_node", parent_span)
            try:
                root_node = await self.get_root_parse_node(response, parent_span, parent_span)
                if not root_node:
                    return None
                value: Optional[Union[str, int, float, bool, datetime, date, time, timedelta,
                                      bytes]] = None
                if response_type == "str":
                    value = root_node.get_str_value()
                elif response_type == "int":
                    value = root_node.get_int_value()
                elif response_type == "float":
                    value = root_node.get_float_value()
                elif response_type == "bool":
                    value = root_node.get_bool_value()
                # generated request builders pass "datetime.datetime", "datetime.date", etc.
                elif response_type in ("datetime", "datetime.datetime"):
                    value = root_node.get_datetime_value()
                elif response_type == "datetime.date":
                    value = root_node.get_date_value()
                elif response_type == "datetime.time":
                    value = root_node.get_time_value()
                elif response_type == "datetime.timedelta":
                    value = root_node.get_timedelta_value()
                else:
                    exc = TypeError(
                        f"Error handling the response, unexpected type {response_type!r}"
                    )
                    parent_span.record_exception(exc)
                    raise exc
                # A null body is a valid response for a supported type
                if value is not None:
                    parent_span.set_attribute(DESERIALIZED_MODEL_NAME_KEY, value.__class__.__name__)
                return value  # type: ignore
            finally:
                _deserialized_span.end()

        finally:
            parent_span.end()

    async def send_no_response_content_async(
        self, request_info: RequestInformation, error_map: Optional[dict[str,
                                                                         type[ParsableFactory]]]
    ) -> None:
        """Excutes the HTTP request specified by the given RequestInformation and returns the
        deserialized primitive response model.
        Args:
            request_info (RequestInformation):the request info to execute.
            error_map (dict[str, type[ParsableFactory]]): the error dict to use in case
            of a failed request.
        """
        parent_span = self.start_tracing_span(request_info, "send_no_response_content_async")
        try:
            if not request_info:
                parent_span.record_exception(REQUEST_IS_NULL)
                raise REQUEST_IS_NULL

            response = await self.get_http_response_message(request_info, parent_span)
            response_handler = self.get_response_handler(request_info)
            if response_handler:
                parent_span.add_event(RESPONSE_HANDLER_EVENT_INVOKED_KEY)
                # NativeResponseHandler hands the native response back through this return
                handled: None = await response_handler.handle_response_async(response, error_map)
                return handled

            await self.throw_failed_responses(response, error_map, parent_span, parent_span)
            return None
        finally:
            parent_span.end()

    def enable_backing_store(self, backing_store_factory: Optional[BackingStoreFactory]) -> None:
        """Enables the backing store proxies for the SerializationWriters and ParseNodes in use.
        Args:
            backing_store_factory (Optional[BackingStoreFactory]): the backing store factory to use.
        """
        self._parse_node_factory = enable_backing_store_for_parse_node_factory(
            self._parse_node_factory
        )
        self._serialization_writer_factory = (
            enable_backing_store_for_serialization_writer_factory(
                self._serialization_writer_factory
            )
        )
        if not any([self._serialization_writer_factory, self._parse_node_factory]):
            raise BackingStoreError("Unable to enable backing store")
        if backing_store_factory:
            BackingStoreFactorySingleton(backing_store_factory=backing_store_factory)

    async def get_root_parse_node(
        self,
        response: httpx.Response,
        parent_span: trace.Span,
        attribute_span: trace.Span,
    ) -> Optional[ParseNode]:
        span = self._start_local_tracing_span("get_root_parse_node", parent_span)

        try:
            payload = response.content
            response_content_type = self.get_response_content_type(response)
            if not response_content_type:
                return None
            return self._parse_node_factory.get_root_parse_node(response_content_type, payload)
        finally:
            span.end()

    def _should_return_none(self, response: httpx.Response) -> bool:
        """Helper function to check if the response should return None.

        Conditions:
            - The response status code is 204 or 304
            - the response content is empty.
            - The response status code is 301 or 302 and the location header is not present.

        Returns:
            bool: True if the response should return None, False otherwise.
        """
        return response.status_code == 204 or response.status_code == 304 or not bool(
            response.content
        ) or (not response.headers.get("location") and response.status_code in [301, 302])

    def _is_redirect_missing_location(
        self, response: httpx.Response, parent_span: trace.Span, attribute_span: trace.Span
    ) -> bool:
        if response.is_redirect:
            if response.has_redirect_location:
                return False
            # Raise a more specific error if the server returned a redirect status code
            # without a location header
            attribute_span.set_status(trace.StatusCode.ERROR)
            _throw_failed_resp_span = self._start_local_tracing_span(
                "throw_failed_responses", parent_span
            )
            _throw_failed_resp_span.set_attribute("status", response.status_code)
            exc = APIError(
                f"The server returned a redirect status code {response.status_code}"
                " without a location header",
                response.status_code,
                response.headers,  # type: ignore
            )
            _throw_failed_resp_span.set_status(trace.StatusCode.ERROR, str(exc))
            attribute_span.record_exception(exc)
            _throw_failed_resp_span.end()
            raise exc
        return True

    async def _get_error_from_response(
        self,
        response: httpx.Response,
        error_map: dict[str, type[ParsableFactory]],
        response_status_code_str: str,
        response_status_code: int,
        attribute_span: trace.Span,
        _throw_failed_resp_span: trace.Span,
    ) -> object:
        error_class = None
        if response_status_code_str in error_map:  # Error Code 400 - <= 599
            error_class = error_map[response_status_code_str]
        elif 400 <= response_status_code < 500 and "4XX" in error_map:  # Error code 4XX
            error_class = error_map["4XX"]
        elif 500 <= response_status_code < 600 and "5XX" in error_map:  # Error code 5XX
            error_class = error_map["5XX"]
        elif "XXX" in error_map:  # Blanket case
            error_class = error_map["XXX"]

        root_node = await self.get_root_parse_node(
            response, _throw_failed_resp_span, _throw_failed_resp_span
        )
        attribute_span.set_attribute(ERROR_BODY_FOUND_KEY, bool(root_node))

        if not root_node or not error_class:
            return None
        _get_obj_ctx = trace.set_span_in_context(_throw_failed_resp_span)
        _get_obj_span = tracer.start_span("get_object_value", context=_get_obj_ctx)
        try:
            return root_node.get_object_value(error_class)
        finally:
            _get_obj_span.end()

    async def throw_failed_responses(
        self,
        response: httpx.Response,
        error_map: Optional[dict[str, type[ParsableFactory]]],
        parent_span: trace.Span,
        attribute_span: trace.Span,
    ) -> None:
        if response.is_success or response.status_code == 304:
            return
        if self._is_redirect_missing_location(response, parent_span, attribute_span) is False:
            return
        try:
            attribute_span.set_status(trace.StatusCode.ERROR)

            _throw_failed_resp_span = self._start_local_tracing_span(
                "throw_failed_responses", parent_span
            )

            response_status_code = response.status_code
            response_status_code_str = str(response_status_code)
            response_headers = response.headers

            _throw_failed_resp_span.set_attribute("status", response_status_code)
            _throw_failed_resp_span.set_attribute(ERROR_MAPPING_FOUND_KEY, bool(error_map))
            if not error_map:
                exc = APIError(
                    "The server returned an unexpected status code and no error class is registered"
                    f" for this code {response_status_code}",
                    response_status_code,
                    response_headers,  # type: ignore
                )
                # set this or ignore as description in set_status?
                _throw_failed_resp_span.set_attribute("status_message", "received_error_response")
                _throw_failed_resp_span.set_status(trace.StatusCode.ERROR, str(exc))
                attribute_span.record_exception(exc)
                raise exc

            if (
                response_status_code_str not in error_map
                and self._error_class_not_in_error_mapping(error_map, response_status_code)
            ):
                exc = APIError(
                    "The server returned an unexpected status code and no error class is registered"
                    f" for this code {response_status_code}",
                    response_status_code,
                    response_headers,  # type: ignore
                )
                attribute_span.record_exception(exc)
                raise exc
            _throw_failed_resp_span.set_attribute("status_message", "received_error_response")

            try:
                error = await self._get_error_from_response(
                    response,
                    error_map,
                    response_status_code_str,
                    response_status_code,
                    attribute_span,
                    _throw_failed_resp_span,
                )
            except Exception as ex:  # a body no parse node can read, e.g. an HTML gateway page
                attribute_span.record_exception(ex)
                exc = APIError(
                    "The server returned an unexpected status code and the error body could not"
                    " be parsed",
                    response_status_code,
                    response_headers,  # type: ignore
                )
                raise exc from ex
            if isinstance(error, APIError):
                error.response_headers = response_headers  # type: ignore
                error.response_status_code = response_status_code
                exc = error
            else:
                exc = APIError(
                    (
                        "The server returned an unexpected status code and the error registered"
                        f" for this code failed to deserialize: {response_status_code}"
                    ),
                    response_status_code,
                    response_headers,  # type: ignore
                )
            raise exc
        finally:
            _throw_failed_resp_span.end()

    async def get_http_response_message(
        self,
        request_info: RequestInformation,
        parent_span: trace.Span,
        claims: str = "",
    ) -> httpx.Response:
        _get_http_resp_span = self._start_local_tracing_span(
            "get_http_response_message", parent_span
        )
        try:
            self.set_base_url_for_request_information(request_info)

            additional_authentication_context = {}
            if claims:
                additional_authentication_context[self.CLAIMS_KEY] = claims

            await self._authentication_provider.authenticate_request(
                request_info, additional_authentication_context
            )

            request = self.get_request_from_request_information(
                request_info, _get_http_resp_span, parent_span
            )
            request_url = request.url
            resp = await self._http_client.send(request)
            if not resp:
                raise ResponseError("Unable to get response from request")
            resp = await self.retry_cae_response_if_required(
                resp, request_info, claims, request_url=request_url
            )
            parent_span.set_attribute(HTTP_RESPONSE_STATUS_CODE, resp.status_code)
            if http_version := resp.http_version:
                parent_span.set_attribute(NETWORK_PROTOCOL_NAME, http_version)

            if content_length := resp.headers.get("Content-Length", None):
                parent_span.set_attribute("http.response.body.size", content_length)

            if content_type := resp.headers.get("Content-Type", None):
                parent_span.set_attribute("http.response.header.content-type", content_type)
        finally:
            _get_http_resp_span.end()
        return resp

    async def retry_cae_response_if_required(
        self,
        resp: httpx.Response,
        request_info: RequestInformation,
        claims: str,
        *,
        request_url: Optional[httpx.URL] = None,
    ) -> httpx.Response:
        parent_span = self.start_tracing_span(request_info, "retry_cae_response_if_required")
        try:
            if resp.status_code != 401 or claims:
                return resp
            challenge = resp.headers.get(self.RESPONSE_AUTH_HEADER, "")
            if not challenge.casefold().startswith(self.BEARER_AUTHENTICATION_SCHEME.casefold()):
                return resp
            claims_match = re.search('claims="([^"]+)"', challenge)
            if not claims_match:
                return resp
            request = self._get_claims_replay(resp, request_info, request_url)
            if request is None:
                return resp
            parent_span.add_event(AUTHENTICATE_CHALLENGED_EVENT_KEY)
            parent_span.set_attribute("http.retry_count", 1)
            replay_response = await self._send_claims_replay(request, claims_match.group(1))
            return resp if replay_response is None else replay_response
        finally:
            parent_span.end()

    def _get_claims_replay(
        self, resp: httpx.Response, request_info: RequestInformation,
        request_url: Optional[httpx.URL]
    ) -> Optional[httpx.Request]:
        try:
            if RESPONSE_REQUEST_KEY in resp.extensions:
                request = resp.extensions[RESPONSE_REQUEST_KEY]
            else:
                request = resp.request
                if not _is_native_transport(self._http_client._transport_for_url(request.url)):
                    return None
            if request_url is None:
                request_url = httpx.URL(request_info.url)
        except (RuntimeError, ValueError, httpx.InvalidURL):
            return None
        if not isinstance(request, httpx.Request):
            return None
        url = request.url
        if (
            resp.extensions.get(RESPONSE_REQUEST_URL_KEY, url) != url
            or request_url.scheme not in ("http", "https") or not request_url.host
            or (request_url.scheme, request_url.host, request_url.port)
            != (url.scheme, url.host, url.port) or not isinstance(request.stream, httpx.ByteStream)
        ):
            return None
        # ByteStream also covers buffered bodies carried through either redirect handler.
        return httpx.Request(
            request.method,
            url,
            headers=request.headers,
            stream=request.stream,
            extensions={
                **request.extensions, CLAIMS_REPLAY_KEY:
                True,
                CLAIMS_REPLAY_INSPECTION_KEY:
                tuple(reversed(resp.extensions.get(CLAIMS_REPLAY_INSPECTION_KEY, ())))
            },
        )

    async def _send_claims_replay(self, request: httpx.Request,
                                  claims: str) -> Optional[httpx.Response]:
        info = RequestInformation()
        info.url = str(request.url)
        try:
            info.http_method = Method(request.method)
        except ValueError:
            pass
        info.content = request.read()
        request.headers.pop("Authorization", None)
        info.headers.add_all(dict(request.headers))
        # Keep the native header values unless authentication changes them.
        before = {key: values.copy() for key, values in info.headers.get_all().items()}
        await self._authentication_provider.authenticate_request(info, {self.CLAIMS_KEY: claims})
        try:
            authenticated_url = httpx.URL(info.url)
        except (ValueError, httpx.InvalidURL):
            return None
        url = request.url
        if (url.scheme, url.host, url.port
            ) != (authenticated_url.scheme, authenticated_url.host, authenticated_url.port):
            return None
        request.url = authenticated_url
        after = info.headers.get_all()
        for key in before.keys() - after.keys():
            request.headers.pop(key, None)
        for key, values in after.items():
            if before.get(key) != values:
                request.headers[key] = ", ".join(sorted(values))
        return await self._http_client.send(request, auth=None, follow_redirects=False)

    def get_response_handler(self, request_info: RequestInformation) -> Any:
        response_handler_option = request_info.request_options.get(ResponseHandlerOption.get_key())
        if response_handler_option and isinstance(response_handler_option, ResponseHandlerOption):
            return response_handler_option.response_handler
        return None

    def set_base_url_for_request_information(self, request_info: RequestInformation) -> None:
        request_info.path_parameters["baseurl"] = self.base_url

    def get_request_from_request_information(
        self,
        request_info: RequestInformation,
        parent_span: trace.Span,
        attribute_span: trace.Span,
    ) -> httpx.Request:
        _get_request_span = self._start_local_tracing_span(
            "get_request_from_request_information", parent_span
        )
        try:
            url = parse.urlparse(request_info.url)
            method = request_info.http_method
            if not method:
                raise RequestError("HTTP method must be provided")

            otel_attributes = {
                HTTP_REQUEST_METHOD: method.value,
                SERVER_ADDRESS: url.hostname,
                URL_SCHEME: url.scheme,
            }

            # A URL set directly (PageIterator, LargeFileUploadTask) has no template
            if request_info.url_template is not None:
                otel_attributes["url.uri_template"] = request_info.url_template
            if url.port is not None:
                otel_attributes["http.port"] = str(url.port)

            if self.observability_options.include_euii_attributes:
                otel_attributes.update({URL_FULL: url.geturl()})

            request_options = {
                self.observability_options.get_key(): self.observability_options,
                "parent_span": parent_span,
                **request_info.request_options,
            }
            request = self._http_client.build_request(
                method=method.value,
                url=request_info.url,
                headers=request_info.request_headers,
                content=request_info.content,
                extensions={REQUEST_OPTIONS_KEY: request_options},
            )

            if content_length := request.headers.get("Content-Length", None):
                otel_attributes.update({"http.request.body.size": content_length})

            if content_type := request.headers.get("Content-Type", None):
                otel_attributes.update({"http.request.header.content-type": content_type})
            attribute_span.set_attributes(otel_attributes)
            _get_request_span.set_attributes(otel_attributes)
            return request
        finally:
            _get_request_span.end()

    async def convert_to_native_async(self, request_info: RequestInformation) -> httpx.Request:
        parent_span = self.start_tracing_span(request_info, "convert_to_native_async")
        try:
            if request_info is None:
                exc = ValueError("request information must be provided")
                parent_span.record_exception(exc)
                raise exc

            self.set_base_url_for_request_information(request_info)
            await self._authentication_provider.authenticate_request(request_info)

            request = self.get_request_from_request_information(
                request_info, parent_span, parent_span
            )
            return request
        finally:
            parent_span.end()

    def _error_class_not_in_error_mapping(
        self, error_map: dict[str, type[ParsableFactory]], status_code: int
    ) -> bool:
        """Helper function to check if the error class corresponding to a response status code
        is not in the error mapping.

        Args:
            error_map (dict[str, type[ParsableFactory]]): The error mapping.
            status_code (int): The response status code.

        Returns:
            bool: True if the error class is not in the error mapping, False otherwise.
        """

        return (
            (400 <= status_code < 500 and "4XX" not in error_map) or
            (500 <= status_code < 600 and "5XX" not in error_map)
        ) and ("XXX" not in error_map)
