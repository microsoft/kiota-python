import asyncio
import logging
import warnings
from datetime import date, datetime, time, timedelta, timezone
from unittest.mock import AsyncMock, Mock, call, patch
from urllib.parse import unquote

import httpx
import pytest
from kiota_abstractions.api_error import APIError
from kiota_abstractions.authentication import (
    AllowedHostsValidator,
    BaseBearerTokenAuthenticationProvider,
)
from kiota_abstractions.method import Method
from kiota_abstractions.native_response_handler import NativeResponseHandler
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.serialization import (
    ParseNode,
    ParseNodeFactoryRegistry,
    SerializationWriterFactoryRegistry,
)
from opentelemetry import trace
from opentelemetry.sdk.trace import SpanProcessor, TracerProvider

import kiota_http.httpx_request_adapter
from kiota_http._exceptions import RequestError
from kiota_http.httpx_request_adapter import HttpxRequestAdapter
from kiota_http.kiota_client_factory import KiotaClientFactory
from kiota_http.middleware import REQUEST_OPTIONS_KEY
from kiota_http.middleware.async_kiota_transport import RESPONSE_REQUEST_URL_KEY
from kiota_http.middleware.middleware import RESPONSE_REQUEST_KEY
from kiota_http.middleware.options import (
    BodyInspectionHandlerOption,
    HeadersInspectionHandlerOption,
    ResponseHandlerOption,
)

from .helpers import MockErrorObject, MockResponseObject

APPLICATION_JSON = "application/json"
BASE_URL = "https://graph.microsoft.com"


@pytest.mark.asyncio
@pytest.mark.parametrize("status, header, claims", [
    (200, None, ""),
    (401, None, ""),
    (401, 'Bearer claims="challenge"', ""),
    (401, 'Bearer claims="challenge"', "previous-claims"),
    (401, "Basic realm=test", ""),
    (401, "Bearer", ""),
])
async def test_cae_span_ends_without_retry(
    status, header, claims, request_adapter, request_info, span_exporter
):
    headers = {"WWW-Authenticate": header} if header else {}
    response = httpx.Response(status, headers=headers)
    request_adapter.get_http_response_message = AsyncMock()
    result = await request_adapter.retry_cae_response_if_required(response, request_info, claims)
    assert result is response
    request_adapter.get_http_response_message.assert_not_awaited()
    spans = span_exporter.get_finished_spans()
    assert [span.name for span in spans] == ["retry_cae_response_if_required - UNKNOWN"]


@pytest.mark.asyncio
@pytest.mark.parametrize("error_type", [None, httpx.ReadError, asyncio.CancelledError])
async def test_cae_span_ends_after_retry(error_type, request_adapter, request_info, span_exporter):
    request_info.url = "https://example.test/initial"
    challenged_request = httpx.Request("GET", "https://example.test/final")
    response = httpx.Response(
        401,
        headers={"WWW-Authenticate": 'Bearer claims="challenge"'},
        request=challenged_request,
        extensions={RESPONSE_REQUEST_KEY: challenged_request},
    )
    retried_response = httpx.Response(200)
    error = error_type("retry interrupted") if error_type else None

    async def retry(request, claims):
        assert request.url == httpx.URL("https://example.test/final")
        assert claims == "challenge"
        if error is not None:
            raise error
        return retried_response

    request_adapter._send_claims_replay = AsyncMock(side_effect=retry)
    if error_type:
        with pytest.raises(error_type) as raised:
            await request_adapter.retry_cae_response_if_required(response, request_info, "")
        assert raised.value is error
    else:
        result = await request_adapter.retry_cae_response_if_required(response, request_info, "")
        assert result is retried_response
    request_adapter._send_claims_replay.assert_awaited_once()
    spans = span_exporter.get_finished_spans()
    assert [span.name for span in spans] == ["retry_cae_response_if_required - UNKNOWN"]
    assert spans[0].attributes["http.retry_count"] == 1
    assert spans[0].events[0].name == "com.microsoft.kiota.authenticate_challenge_received"


@pytest.mark.asyncio
async def test_cae_retry_uses_the_resolved_relative_request_url(
    auth_provider, request_info, mock_otel_span
):
    sent = []

    def handle(request):
        sent.append(request.url)
        if len(sent) == 1:
            return httpx.Response(
                401, headers={"WWW-Authenticate": 'Bearer claims="challenge"', "X-Result": "initial"},
                content=b"challenge", request=request
            )
        return httpx.Response(200, headers={"X-Result": "retry"}, content=b"success")

    auth_provider.authenticate_request = AsyncMock()
    request_info.http_method = Method.GET
    request_info.url = "/users"
    headers = HeadersInspectionHandlerOption()
    bodies = BodyInspectionHandlerOption(inspect_response_body=True)
    request_info.add_request_options([headers, bodies])
    client = httpx.AsyncClient(
        base_url="https://example.test", transport=httpx.MockTransport(handle)
    )
    async with KiotaClientFactory.create_with_default_middleware(client) as client:
        adapter = HttpxRequestAdapter(auth_provider, http_client=client)
        response = await adapter.get_http_response_message(request_info, mock_otel_span)

    assert response.status_code == 200
    assert sent == [httpx.URL("https://example.test/users")] * 2
    initial, replay = auth_provider.authenticate_request.await_args_list
    assert initial == call(request_info, {})
    assert replay.args[0].url == "https://example.test/users"
    assert replay.args[1] == {"claims": "challenge"}
    assert headers.response_headers.get("X-Result") == {"retry"}
    assert headers.response_headers.get("WWW-Authenticate") == set()
    assert bodies.response_body == response.content == b"success"


@pytest.mark.asyncio
@pytest.mark.parametrize("same_origin", [True, False])
async def test_cae_replay_preserves_query_auth_and_retry_policy(
    same_origin, auth_provider, mock_otel_span
):
    sent = []

    def handle(request):
        sent.append(str(request.url))
        if len(sent) == 1:
            return httpx.Response(
                401, headers={"WWW-Authenticate": 'Bearer claims="test"'}, request=request
            )
        if len(sent) == 2:
            return httpx.Response(503, headers={"Retry-After": "0"})
        return httpx.Response(200)

    async def authenticate(info, context):
        if context:
            target = "example.test" if same_origin else "other.example.test"
            info.url = f"https://{target}/users?key=test"

    auth_provider.authenticate_request = AsyncMock(side_effect=authenticate)
    info = RequestInformation(Method.GET)
    info.url = "https://example.test/users"
    client = httpx.AsyncClient(transport=httpx.MockTransport(handle))
    async with KiotaClientFactory.create_with_default_middleware(client) as client:
        adapter = HttpxRequestAdapter(auth_provider, http_client=client)
        response = await adapter.get_http_response_message(info, mock_otel_span)

    if same_origin:
        assert response.status_code == 200
        assert sent == [info.url] + ["https://example.test/users?key=test"] * 2
    else:
        assert response.status_code == 401
        assert sent == [info.url]
    assert auth_provider.authenticate_request.await_count == 2


@pytest.mark.asyncio
@pytest.mark.parametrize("redirect_status", [303, 307])
async def test_cae_retries_only_the_final_redirect_request(
    redirect_status, auth_provider, mock_otel_span
):
    sent = []
    final_method, final_body = ("GET", b"") if redirect_status == 303 else ("POST", b"payload")

    def handle(request):
        sent.append((
            request.url.path, request.method, request.content, request.headers.get("Authorization")
        ))
        if request.url.path == "/start":
            return httpx.Response(redirect_status, headers={"Location": "/final"})
        return httpx.Response(
            401, headers={"WWW-Authenticate": 'Bearer claims="challenge"'}, request=request
        )

    async def authenticate(info, context):
        token = "claims" if context else "initial"
        info.headers.add("Authorization", f"Bearer {token}")

    auth_provider.authenticate_request = AsyncMock(side_effect=authenticate)
    info = RequestInformation(Method.POST)
    info.url = "https://example.test/start"
    info.content = b"payload"
    client = httpx.AsyncClient(transport=httpx.MockTransport(handle))
    async with KiotaClientFactory.create_with_default_middleware(client) as client:
        adapter = HttpxRequestAdapter(auth_provider, http_client=client)
        response = await adapter.get_http_response_message(info, mock_otel_span)

    assert response.status_code == 401
    assert sent == [
        ("/start", "POST", b"payload", "Bearer initial"),
        ("/final", final_method, final_body, "Bearer initial"),
        ("/final", final_method, final_body, "Bearer claims"),
    ]
    assert auth_provider.authenticate_request.await_count == 2
    replay_info, context = auth_provider.authenticate_request.await_args.args
    assert replay_info.url == "https://example.test/final"
    assert context == {"claims": "challenge"}


@pytest.mark.asyncio
@pytest.mark.parametrize("with_stream", [False, True])
async def test_cae_requires_a_known_buffered_request(auth_provider, mock_otel_span, with_stream):

    async def stream():
        yield b"payload"

    challenged_request = (
        httpx.Request("POST", "https://example.test/", content=stream()) if with_stream else None
    )
    handle = Mock(
        return_value=httpx.Response(
            401, headers={"WWW-Authenticate": 'Bearer claims="test"'}, request=challenged_request
        )
    )
    auth_provider.authenticate_request = AsyncMock()
    info = RequestInformation(Method.GET)
    info.url = "https://example.test/"
    async with KiotaClientFactory.create_with_default_middleware(
        httpx.AsyncClient(transport=httpx.MockTransport(handle))
    ) as client:
        adapter = HttpxRequestAdapter(auth_provider, http_client=client)
        result = await adapter.get_http_response_message(info, mock_otel_span)

    assert result.status_code == 401
    handle.assert_called_once()
    auth_provider.authenticate_request.assert_awaited_once()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "response_url, extensions", [
        ("https://other.example.test/final", {}),
        ("http://example.test/final", {}),
        ("https://example.test:8443/final", {}),
        (
            "https://example.test/final", {
                RESPONSE_REQUEST_URL_KEY: httpx.URL("https://other.example.test/final"),
            }
        ),
        ("https://example.test/final", {
            RESPONSE_REQUEST_URL_KEY: None
        }),
    ],
    ids=["host", "scheme", "port", "saved-cross-origin", "saved-missing-url"]
)
async def test_cae_does_not_retry_an_unverified_response_origin(
    response_url, extensions, request_adapter, request_info, mock_otel_span
):
    request_info.http_method = Method.GET
    request_info.url = "https://example.test/users"
    response = httpx.Response(
        401,
        headers={"WWW-Authenticate": 'Bearer claims="challenge"'},
        request=httpx.Request("GET", response_url),
        extensions=extensions,
    )
    response.extensions[RESPONSE_REQUEST_KEY] = response.request
    request_adapter._http_client.send = AsyncMock(return_value=response)
    authenticate_request = AsyncMock()
    request_adapter._authentication_provider.authenticate_request = authenticate_request

    result = await request_adapter.get_http_response_message(request_info, mock_otel_span)

    assert result is response
    request_adapter._http_client.send.assert_awaited_once()
    authenticate_request.assert_awaited_once_with(request_info, {})


@pytest.mark.asyncio
async def test_http_response_message_span_ends_on_transport_failure(
    auth_provider, request_info, span_exporter
):

    def request_handler(request):
        raise httpx.ReadError("connection reset")

    client = httpx.AsyncClient(transport=httpx.MockTransport(request_handler))
    request_adapter = HttpxRequestAdapter(auth_provider, http_client=client)
    request_info.http_method = Method.GET
    request_info.url = BASE_URL
    with pytest.raises(httpx.ReadError):
        await request_adapter.send_no_response_content_async(request_info, None)
    assert [span.name for span in span_exporter.get_finished_spans()] == [
        "get_request_from_request_information", "get_http_response_message",
        "send_no_response_content_async - UNKNOWN"
    ]


def test_request_span_ends_without_http_method(
    request_adapter, request_info, mock_otel_span, span_exporter
):
    request_info.url = BASE_URL
    with pytest.raises(RequestError):
        request_adapter.get_request_from_request_information(
            request_info, mock_otel_span, mock_otel_span
        )
    assert [span.name for span in span_exporter.get_finished_spans()
            ] == ["get_request_from_request_information"]


@pytest.mark.asyncio
@pytest.mark.parametrize("send, response_type, span_names", [
    (
        HttpxRequestAdapter.send_collection_async, MockResponseObject,
        ["get_root_parse_node", "get_collection_of_object_values", "send_collection_async - UNKNOWN"]
    ),
    (
        HttpxRequestAdapter.send_collection_of_primitive_async, int, [
            "get_root_parse_node", "get_collection_of_primitive_values",
            "send_collection_of_primitive_async - UNKNOWN"
        ]
    ),
    (
        HttpxRequestAdapter.send_primitive_async, "int",
        ["get_root_parse_node", "get_root_parse_node", "send_primitive_async - UNKNOWN"]
    ),
])
async def test_deserialization_span_ends_without_content_type(
    send, response_type, span_names, request_adapter, request_info,
    mock_primitive_response_with_no_content_type_header, span_exporter
):
    request_adapter.get_http_response_message = AsyncMock(
        return_value=mock_primitive_response_with_no_content_type_header
    )
    assert await send(request_adapter, request_info, response_type, None) is None
    assert [span.name for span in span_exporter.get_finished_spans()] == span_names


@pytest.mark.asyncio
async def test_deserialization_span_ends_when_deserialization_fails(
    request_adapter, request_info, mock_user_response, span_exporter
):
    root_node = Mock()
    root_node.get_object_value.side_effect = ValueError("unreadable payload")
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_user_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=root_node)
    with pytest.raises(ValueError):
        await request_adapter.send_async(request_info, MockResponseObject, None)
    assert [span.name for span in span_exporter.get_finished_spans()
            ] == ["get_object_value", "send_async - UNKNOWN"]

def test_create_request_adapter(auth_provider):
    request_adapter = HttpxRequestAdapter(auth_provider)
    assert request_adapter._authentication_provider is auth_provider
    assert isinstance(request_adapter._parse_node_factory, ParseNodeFactoryRegistry)
    assert isinstance(
        request_adapter._serialization_writer_factory,
        SerializationWriterFactoryRegistry,
    )
    assert isinstance(request_adapter._http_client, httpx.AsyncClient)
    assert request_adapter.base_url == ""


def test_create_request_adapter_no_auth_provider():
    with pytest.raises(TypeError):
        HttpxRequestAdapter(None)


def test_set_base_url(auth_provider):
    request_adapter = HttpxRequestAdapter(auth_provider)
    assert request_adapter.base_url == ""
    request_adapter.base_url = BASE_URL
    assert request_adapter.base_url == BASE_URL


def test_base_url_trailing_slash_is_removed(auth_provider):
    # httpx adds a trailing slash to a base url that has a path
    http_client = httpx.AsyncClient(base_url="https://example.com/v1")
    request_adapter = HttpxRequestAdapter(auth_provider, http_client=http_client)
    request_info = RequestInformation(Method.GET, "{+baseurl}/users")
    request_adapter.set_base_url_for_request_information(request_info)
    assert request_info.url == "https://example.com/v1/users"

    request_adapter.base_url = "https://example.com/v2/"
    request_adapter.set_base_url_for_request_information(request_info)
    assert request_info.url == "https://example.com/v2/users"


def test_get_serialization_writer_factory(request_adapter):
    assert isinstance(
        request_adapter.get_serialization_writer_factory(),
        SerializationWriterFactoryRegistry,
    )


def test_get_response_content_type(request_adapter, simple_success_response):
    content_type = request_adapter.get_response_content_type(simple_success_response)
    assert content_type == APPLICATION_JSON


def test_get_response_content_type_with_whitespace(request_adapter):
    resp = httpx.Response(
        status_code=200,
        headers={"content-type": "application/json ; charset=utf-8"},
    )
    content_type = request_adapter.get_response_content_type(resp)
    assert content_type == APPLICATION_JSON


def test_set_base_url_for_request_information(request_adapter, request_info):
    request_adapter.base_url = BASE_URL
    request_adapter.set_base_url_for_request_information(request_info)
    assert request_info.path_parameters["baseurl"] == BASE_URL


def test_get_request_from_request_information(request_adapter, request_info, mock_otel_span):
    request_info.http_method = Method.GET
    request_info.url = BASE_URL
    request_info.content = bytes("hello world", "utf_8")
    span = mock_otel_span
    req = request_adapter.get_request_from_request_information(request_info, span, span)
    assert isinstance(req, httpx.Request)
    assert REQUEST_OPTIONS_KEY in req.extensions
    assert req.extensions[REQUEST_OPTIONS_KEY]


def test_raw_url_request_has_no_uri_template_attribute(request_adapter, request_info, span_exporter, caplog):
    request_info.http_method = Method.GET
    request_info.url = "https://graph.microsoft.com/v1.0/me/messages?$skiptoken=abc"
    span = kiota_http.httpx_request_adapter.tracer.start_span("parent")

    with caplog.at_level(logging.WARNING, logger="opentelemetry"):
        request_adapter.get_request_from_request_information(request_info, span, span)
    span.end()

    assert not [r for r in caplog.records if "url.uri_template" in r.getMessage()]
    assert all("url.uri_template" not in s.attributes for s in span_exporter.get_finished_spans())


def test_templated_request_keeps_its_uri_template_attribute(request_adapter, span_exporter):
    request_info = RequestInformation(Method.GET, "{+baseurl}/me/messages")
    request_info.path_parameters = {"baseurl": BASE_URL}
    span = kiota_http.httpx_request_adapter.tracer.start_span("parent")

    request_adapter.get_request_from_request_information(request_info, span, span)
    span.end()

    assert {s.attributes.get("url.uri_template") for s in span_exporter.get_finished_spans()} == {
        "{+baseurl}/me/messages"
    }


def test_get_response_handler(request_adapter, request_info):
    response_handler_option = ResponseHandlerOption(response_handler=NativeResponseHandler())

    request_info.http_method = Method.GET
    request_info.url = BASE_URL
    request_info.content = bytes("hello world", "utf_8")
    request_info.add_request_options([response_handler_option])
    response_handler = request_adapter.get_response_handler(request_info)
    assert isinstance(response_handler, NativeResponseHandler)


def test_enable_backing_store(request_adapter):
    request_adapter.enable_backing_store(None)
    assert request_adapter._parse_node_factory
    assert request_adapter._serialization_writer_factory


@pytest.mark.asyncio
async def test_get_root_parse_node(request_adapter, simple_success_response):
    assert simple_success_response.text == '{"message":"Success!"}'
    assert simple_success_response.status_code == 200
    content_type = request_adapter.get_response_content_type(simple_success_response)
    assert content_type == "application/json"

    with pytest.raises(Exception) as e:
        await request_adapter.get_root_parse_node(simple_success_response)


@pytest.mark.asyncio
async def test_get_root_parse_node_no_content_type_header_return_null(
    request_adapter, mock_primitive_response_with_no_content_type_header
):
    assert mock_primitive_response_with_no_content_type_header.status_code == 200
    content_type = request_adapter.get_response_content_type(
        mock_primitive_response_with_no_content_type_header
    )
    assert not content_type
    result = await request_adapter.get_root_parse_node(
        mock_primitive_response_with_no_content_type_header, None, None
    )
    assert result is None


@pytest.mark.asyncio
async def test_does_not_throw_failed_responses_on_success(request_adapter, simple_success_response):
    try:
        assert simple_success_response.text == '{"message":"Success!"}'
        assert simple_success_response.status_code == 200
        content_type = request_adapter.get_response_content_type(simple_success_response)
        assert content_type == "application/json"
    except APIError as e:
        assert False, f"'Function raised an exception {e}"


@pytest.mark.asyncio
async def test_throw_failed_responses_null_error_map(
    request_adapter, simple_error_response, mock_otel_span
):
    assert simple_error_response.text == '{"error":"not found"}'
    assert simple_error_response.status_code == 404
    content_type = request_adapter.get_response_content_type(simple_error_response)
    assert content_type == "application/json"

    with pytest.raises(APIError) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(simple_error_response, None, span, span)
    assert (
        str(e.value.message) == "The server returned an unexpected status code and"
        " no error class is registered for this code 404"
    )
    assert e.value.response_status_code == 404


@pytest.mark.asyncio
async def test_throw_failed_responses_no_error_class(
    request_adapter, simple_error_response, mock_error_500_map, mock_otel_span
):
    assert simple_error_response.text == '{"error":"not found"}'
    assert simple_error_response.status_code == 404
    content_type = request_adapter.get_response_content_type(simple_error_response)
    assert content_type == "application/json"

    with pytest.raises(APIError) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(
            simple_error_response, mock_error_500_map, span, span
        )
    assert (
        str(e.value.message) == "The server returned an unexpected status code and"
        " no error class is registered for this code 404"
    )
    assert e.value.response_status_code == 404


@pytest.mark.asyncio
async def test_throw_failed_responses_not_apierror(
    request_adapter, mock_error_500_map, mock_error_object, mock_otel_span
):
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_error_object)
    resp = httpx.Response(status_code=500, headers={"Content-Type": "application/json"})
    assert resp.status_code == 500
    content_type = request_adapter.get_response_content_type(resp)
    assert content_type == "application/json"

    with pytest.raises(Exception) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(resp, mock_error_500_map, span, span)
    assert (
        str(e.value.message) == "The server returned an unexpected status code and the error"
        " registered for this code failed to deserialize: 500"
    )


@pytest.mark.asyncio
async def test_throw_failed_responses_empty_error_body(
    request_adapter, mock_apierror_XXX_map, mock_otel_span
):
    resp = httpx.Response(status_code=503)
    assert request_adapter.get_response_content_type(resp) is None

    with pytest.raises(APIError) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(resp, mock_apierror_XXX_map, span, span)
    assert (
        str(e.value.message) == "The server returned an unexpected status code and the error"
        " registered for this code failed to deserialize: 503"
    )
    assert e.value.response_status_code == 503


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "root_node", [
        None,
        MockErrorObject,
        Mock(get_object_value=Mock(side_effect=ValueError("unexpected value"))),
    ],
    ids=["no error body", "error body", "error body that fails to deserialize"]
)
async def test_throw_failed_responses_ends_every_span(
    root_node, request_adapter, mock_apierror_XXX_map, mock_otel_span, monkeypatch
):
    processor = Mock(spec=SpanProcessor)
    provider = TracerProvider()
    provider.add_span_processor(processor)
    monkeypatch.setattr("kiota_http.httpx_request_adapter.tracer", provider.get_tracer(__name__))
    request_adapter.get_root_parse_node = AsyncMock(return_value=root_node)
    resp = httpx.Response(status_code=503, headers={"Content-Type": "application/json"})

    with pytest.raises(APIError):
        await request_adapter.throw_failed_responses(
            resp, mock_apierror_XXX_map, mock_otel_span, mock_otel_span
        )
    started = [start.args[0] for start in processor.on_start.call_args_list]
    assert "throw_failed_responses" in [s.name for s in started]
    assert [s.name for s in started if s.end_time is None] == []


@pytest.mark.asyncio
async def test_throw_failed_responses_4XX(
    request_adapter, mock_apierror_map, mock_error_object, mock_otel_span
):
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_error_object)
    resp = httpx.Response(status_code=400, headers={"Content-Type": "application/json"})
    assert resp.status_code == 400
    content_type = request_adapter.get_response_content_type(resp)
    assert content_type == "application/json"

    with pytest.raises(APIError) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(resp, mock_apierror_map, span, span)
    assert str(e.value.message) == "Resource not found"


@pytest.mark.asyncio
async def test_throw_failed_responses_5XX(
    request_adapter, mock_apierror_map, mock_error_object, mock_otel_span
):
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_error_object)
    resp = httpx.Response(status_code=500, headers={"Content-Type": "application/json"})
    assert resp.status_code == 500
    content_type = request_adapter.get_response_content_type(resp)
    assert content_type == "application/json"

    with pytest.raises(APIError) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(resp, mock_apierror_map, span, span)
    assert str(e.value.message) == "Custom Internal Server Error"


@pytest.mark.asyncio
async def test_throw_failed_responses_unparsable_error_body(
    request_adapter, mock_apierror_XXX_map, mock_otel_span
):
    resp = httpx.Response(
        status_code=502,
        headers={"Content-Type": "text/html"},
        content=b"<html><body>502 Bad Gateway</body></html>",
    )
    assert resp.status_code == 502
    content_type = request_adapter.get_response_content_type(resp)
    assert content_type == "text/html"

    attribute_span = Mock()
    with pytest.raises(APIError) as e:
        await request_adapter.throw_failed_responses(
            resp, mock_apierror_XXX_map, mock_otel_span, attribute_span
        )
    assert ("The server returned an unexpected status code and the error body could not be parsed"
            ) in str(e.value.message)
    assert "text/html" not in str(e.value.message)
    assert e.value.response_status_code == 502
    assert "text/html" in str(e.value.__cause__)
    attribute_span.record_exception.assert_called_once_with(e.value.__cause__)


@pytest.mark.asyncio
async def test_throw_failed_responses_lets_cancellation_through(
    request_adapter, mock_apierror_XXX_map, mock_otel_span
):
    resp = httpx.Response(status_code=502, headers={"Content-Type": "text/html"}, content=b"<html>")
    request_adapter._get_error_from_response = AsyncMock(side_effect=asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        span = mock_otel_span
        await request_adapter.throw_failed_responses(resp, mock_apierror_XXX_map, span, span)


@pytest.mark.asyncio
async def test_throw_failed_responses_XXX(
    request_adapter, mock_apierror_XXX_map, mock_error_object, mock_otel_span
):
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_error_object)
    resp = httpx.Response(status_code=500, headers={"Content-Type": "application/json"})
    assert resp.status_code == 500
    content_type = request_adapter.get_response_content_type(resp)
    assert content_type == "application/json"

    with pytest.raises(APIError) as e:
        span = mock_otel_span
        await request_adapter.throw_failed_responses(resp, mock_apierror_XXX_map, span, span)
    assert str(e.value.message) == "OdataError"


@pytest.mark.asyncio
async def test_send_async(request_adapter, request_info, mock_user_response, mock_user):
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_user_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_user)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.headers.get("content-type") == "application/json"
    final_result = await request_adapter.send_async(request_info, MockResponseObject, {})
    assert final_result.display_name == mock_user.display_name
    assert final_result.office_location == mock_user.office_location
    assert final_result.business_phones == mock_user.business_phones
    assert final_result.age == mock_user.age
    assert final_result.gpa == mock_user.gpa
    assert final_result.is_active == mock_user.is_active
    assert final_result.mobile_phone == mock_user.mobile_phone


@pytest.mark.asyncio
async def test_send_collection_async(request_adapter, request_info, mock_users_response, mock_user):
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_users_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_user)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.headers.get("content-type") == "application/json"
    final_result = await request_adapter.send_collection_async(request_info, MockResponseObject, {})
    assert final_result[0].display_name == mock_user.display_name
    assert final_result[1].office_location == mock_user.office_location
    assert final_result[0].business_phones == mock_user.business_phones
    assert final_result[1].age == mock_user.age
    assert final_result[1].gpa == mock_user.gpa
    assert final_result[0].is_active == mock_user.is_active
    assert final_result[1].mobile_phone == mock_user.mobile_phone


@pytest.mark.asyncio
async def test_send_collection_of_primitive_async(
    request_adapter, request_info, mock_primitive_collection_response, mock_primitive
):
    request_adapter.get_http_response_message = AsyncMock(
        return_value=mock_primitive_collection_response
    )
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_primitive)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.headers.get("content-type") == "application/json"
    final_result = await request_adapter.send_collection_of_primitive_async(request_info, float, {})
    assert final_result == [12.1, 12.2, 12.3, 12.4, 12.5]


@pytest.mark.asyncio
async def test_send_primitive_async(
    request_adapter, request_info, mock_primitive_response, mock_primitive
):
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_primitive_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_primitive)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.headers.get("content-type") == "application/json"
    final_result = await request_adapter.send_primitive_async(request_info, "float", {})
    assert final_result == 22.3


@pytest.mark.asyncio
async def test_send_primitive_async_bytes(
    request_adapter, request_info, mock_primitive_response_bytes, mock_primitive
):
    request_adapter.get_http_response_message = AsyncMock(
        return_value=mock_primitive_response_bytes
    )
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_primitive)
    resp = await request_adapter.get_http_response_message(request_info)
    assert (
        resp.headers.get("content-type") ==
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )
    final_result = await request_adapter.send_primitive_async(request_info, "bytes", {})
    assert final_result == b"Hello World"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "response_type, getter, expected",
    [
        (
            "datetime.datetime", "get_datetime_value",
            datetime(2024, 2, 3, 4, 5, 6, tzinfo=timezone.utc)
        ),
        ("datetime", "get_datetime_value", datetime(2024, 2, 3, 4, 5, 6, tzinfo=timezone.utc)),
        ("datetime.date", "get_date_value", date(2024, 2, 3)),
        ("datetime.time", "get_time_value", time(4, 5, 6)),
        ("datetime.timedelta", "get_timedelta_value", timedelta(hours=1, minutes=30)),
    ],
)
async def test_send_primitive_async_date_and_time_types(
    request_adapter, request_info, mock_primitive_response, response_type, getter, expected
):
    # Generated request builders pass the annotated type name, e.g. "datetime.date"
    root_node = Mock(spec=ParseNode)
    getattr(root_node, getter).return_value = expected
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_primitive_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=root_node)
    final_result = await request_adapter.send_primitive_async(request_info, response_type, {})
    assert final_result == expected
    getattr(root_node, getter).assert_called_once_with()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "response_type, getter", [
        ("str", "get_str_value"), ("int", "get_int_value"), ("float", "get_float_value"),
        ("bool", "get_bool_value"), ("datetime.date", "get_date_value")
    ]
)
async def test_send_primitive_async_null_value_returns_none(
    request_adapter, request_info, sample_headers, response_type, getter
):
    # A JSON body of null parses to no value for every supported type
    root_node = Mock(spec=ParseNode)
    getattr(root_node, getter).return_value = None
    response = httpx.Response(200, content=b"null", headers=sample_headers)
    request_adapter.get_http_response_message = AsyncMock(return_value=response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=root_node)
    assert await request_adapter.send_primitive_async(request_info, response_type, {}) is None
    getattr(root_node, getter).assert_called_once_with()


@pytest.mark.asyncio
async def test_send_primitive_async_unknown_type_raises(
    request_adapter, request_info, mock_primitive_response, mock_primitive
):
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_primitive_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_primitive)
    with pytest.raises(TypeError, match="unexpected type 'decimal'"):
        await request_adapter.send_primitive_async(request_info, "decimal", {})


@pytest.mark.asyncio
async def test_send_primitive_async_no_content_returns_null(
    request_adapter, request_info, mock_primitive_response_with_no_content, mock_primitive
):
    request_adapter.get_http_response_message = AsyncMock(
        return_value=mock_primitive_response_with_no_content
    )
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_primitive)
    resp = await request_adapter.get_http_response_message(request_info)
    assert (
        resp.headers.get("content-type") ==
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )
    final_result = await request_adapter.send_primitive_async(request_info, "bytes", {})
    assert final_result is None


@pytest.mark.asyncio
async def test_send_primitive_async_no_content_type_header_returns_null(
    request_adapter, request_info, mock_primitive_response_with_no_content_type_header,
    mock_primitive
):
    request_adapter.get_http_response_message = AsyncMock(
        return_value=mock_primitive_response_with_no_content_type_header
    )
    request_adapter.get_root_parse_node = AsyncMock(return_value=None)
    resp = await request_adapter.get_http_response_message(request_info)
    assert not resp.headers.get("content-type")
    final_result = await request_adapter.send_primitive_async(request_info, "float", {})
    assert final_result is None


@pytest.mark.asyncio
async def test_send_primitive_async_no_content(
    request_adapter, request_info, mock_no_content_response
):
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_no_content_response)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.headers.get("content-type") == "application/json"
    final_result = await request_adapter.send_primitive_async(request_info, float, {})
    assert final_result is None


@pytest.mark.asyncio
async def test_convert_to_native_async(request_adapter, request_info):
    request_info.http_method = Method.GET
    request_info.url = BASE_URL
    request_info.content = bytes("hello world", "utf_8")
    req = await request_adapter.convert_to_native_async(request_info)
    assert isinstance(req, httpx.Request)


@pytest.mark.asyncio
async def test_convert_to_native_async_expands_base_url():
    token_provider = Mock()
    token_provider.get_authorization_token = AsyncMock(return_value="token")
    token_provider.get_allowed_hosts_validator.return_value = AllowedHostsValidator(
        ["graph.microsoft.com"]
    )
    adapter = HttpxRequestAdapter(BaseBearerTokenAuthenticationProvider(token_provider))
    adapter.base_url = BASE_URL
    request_info = RequestInformation(Method.GET, "{+baseurl}/users")
    req = await adapter.convert_to_native_async(request_info)
    assert str(req.url) == f"{BASE_URL}/users"
    assert req.headers["Authorization"] == "Bearer token"


@pytest.mark.asyncio
async def test_observability(
    request_adapter, request_info, mock_user_response, mock_user, mock_otel_span
):
    """Ensures the otel tracer and created spans are set and called correctly."""
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_user_response)
    request_adapter.get_root_parse_node = AsyncMock(return_value=mock_user)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.headers.get("content-type") == "application/json"
    with patch("kiota_http.httpx_request_adapter.tracer") as tracer:
        tracer.start_span(return_value=mock_otel_span)
        final_result = await request_adapter.send_async(request_info, MockResponseObject, {})
        assert tracer is not None
        # check if the send_async span is created
        tracer.start_span.assert_called
    assert final_result.display_name == mock_user.display_name
    assert not trace.get_current_span().is_recording()


@pytest.mark.asyncio
async def test_retries_on_cae_failure(
    request_adapter, request_info_mock, mock_cae_failure_response, mock_otel_span, span_exporter
):
    challenged_request = httpx.Request("GET", "https://example.com")
    mock_cae_failure_response.request = challenged_request
    mock_cae_failure_response.extensions[RESPONSE_REQUEST_KEY] = challenged_request
    request_adapter._http_client.send = AsyncMock(return_value=mock_cae_failure_response)
    request_adapter._authentication_provider.authenticate_request = AsyncMock()
    resp = await request_adapter.get_http_response_message(request_info_mock, mock_otel_span)
    assert isinstance(resp, httpx.Response)
    initial, replay = request_adapter._authentication_provider.authenticate_request.await_args_list
    assert initial == call(request_info_mock, {})
    assert replay.args[0].url == str(challenged_request.url)
    assert replay.args[1] == {
        "claims": (
            "eyJhY2Nlc3NfdG9rZW4iOnsibmJmIjp7ImVzc2VudGlhbCI6dHJ1ZSwgInZhbH"
            "VlIjoiMTYwNDEwNjY1MSJ9fX0="
        )
    }
    cae_spans = [
        span for span in span_exporter.get_finished_spans()
        if span.name.startswith("retry_cae_response_if_required - ")
    ]
    assert request_adapter._http_client.send.await_count == 2
    assert len(cae_spans) == 1
    assert cae_spans[0].attributes["http.retry_count"] == 1


@pytest.mark.asyncio
async def test_send_primitive_async_304_no_location_header_returns_null(
    request_adapter, request_info
):
    mock_304_response = httpx.Response(
        status_code=304, headers={"Content-Type": "application/json"}
    )
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_304_response)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.status_code == 304
    assert "location" not in resp.headers
    final_result = await request_adapter.send_primitive_async(request_info, "float", {})
    assert final_result is None


@pytest.mark.asyncio
async def test_send_primitive_async_301_no_location_header_throws(request_adapter, request_info):
    mock_301_response = httpx.Response(
        status_code=301, headers={"Content-Type": "application/json"}
    )
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_301_response)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.status_code == 301
    assert "location" not in resp.headers
    with pytest.raises(APIError) as e:
        await request_adapter.send_primitive_async(request_info, "float", {})
    assert e is not None
    assert e.value.response_status_code == 301


@pytest.mark.asyncio
async def test_send_primitive_async_302_with_location_header_does_not_throw(
    request_adapter, request_info
):
    mock_302_response = httpx.Response(
        status_code=302,
        headers={
            "Content-Type": "application/json",
            "location": "https://example.com"
        }
    )
    request_adapter.get_http_response_message = AsyncMock(return_value=mock_302_response)
    resp = await request_adapter.get_http_response_message(request_info)
    assert resp.status_code == 302
    assert "location" in resp.headers
    await request_adapter.send_primitive_async(request_info, "float", {})

def test_httpx_request_adapter_uses_base_url_parameter(auth_provider):
    with pytest.warns(DeprecationWarning, match="base_url argument is deprecated"):
        request_adapter = HttpxRequestAdapter(auth_provider, base_url="https://no.com")
    assert request_adapter.base_url == "https://no.com"

def test_httpx_request_adapter_base_url_parameter_wins_over_http_client(auth_provider):
    http_client = httpx.AsyncClient(base_url=BASE_URL)
    with pytest.warns(DeprecationWarning, match="base_url argument is deprecated"):
        request_adapter = HttpxRequestAdapter(auth_provider, http_client=http_client, base_url="https://no.com")
    assert request_adapter.base_url == "https://no.com"

def test_httpx_request_adapter_empty_base_url_parameter_warns_and_uses_http_client(auth_provider):
    http_client = httpx.AsyncClient(base_url=BASE_URL)
    with pytest.warns(DeprecationWarning, match="base_url argument is deprecated"):
        request_adapter = HttpxRequestAdapter(auth_provider, http_client=http_client, base_url="")
    assert request_adapter.base_url == BASE_URL

def test_httpx_request_adapter_uses_http_client_base_url(auth_provider):
    http_client = httpx.AsyncClient(base_url=BASE_URL)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        request_adapter = HttpxRequestAdapter(auth_provider, http_client=http_client)
    assert request_adapter.base_url == BASE_URL
