# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation.  All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

from enum import Enum
from typing import Any, Optional
from urllib.parse import unquote_plus, urlencode, urlparse, urlunparse

from ..headers_collection import HeadersCollection
from ..request_information import RequestInformation
from .allowed_hosts_validator import AllowedHostsValidator
from .authentication_header_option import AuthenticationHeaderOption
from .authentication_provider import AuthenticationProvider


class KeyLocation(Enum):
    """
    Defines the locations a key can be used.
    """

    QueryParameter = "query_parameter"
    Header = "header"


class ApiKeyAuthenticationProvider(AuthenticationProvider):
    """
    Adds an API Key to the request.
    """

    def __init__(
        self,
        key_location: KeyLocation,
        api_key: str,
        parameter_name: str,
        allowed_hosts: Optional[list[str]] = None,
    ) -> None:
        if not isinstance(key_location, KeyLocation):
            err = "key_location can only be 'query_parameter' or 'header'"
            raise ValueError(err)

        if not all([isinstance(api_key, str), api_key]):
            err = f"api_key can only be a string but you supplied {api_key!r}"
            raise ValueError(err)

        if not all([isinstance(parameter_name, str), parameter_name]):
            raise ValueError(
                f"parameter_name can only be a string but you supplied {parameter_name!r}"
            )

        if allowed_hosts is None:
            allowed_hosts = []

        self.key_location = key_location
        self.api_key = api_key
        self.parameter_name = parameter_name
        self.allowed_hosts_validator = AllowedHostsValidator(allowed_hosts)

    async def authenticate_request(
        self,
        request: RequestInformation,
        additional_authentication_context: Optional[dict[str, Any]] = None,
    ) -> None:
        """
        Ensures that the API key is placed in the correct location for a request.
        """
        if request is None:
            raise ValueError("request can not be empty")

        if not self.allowed_hosts_validator.is_url_host_valid(request.url):
            return

        parsed_url = urlparse(request.url)
        if parsed_url.scheme != "https" and not (
            parsed_url.scheme == "http"
            and parsed_url.hostname in {"localhost", "::1", "127.0.0.1"}
        ):
            raise ValueError("API key authentication requires HTTPS")

        if self.key_location == KeyLocation.QueryParameter:
            # Keep the other parameters exactly as they are, including repeated names,
            # and replace only the ones that carry the API key.
            pairs = parsed_url.query.split("&") if parsed_url.query else []
            query = [
                pair for pair in pairs
                if unquote_plus(pair.split("=", 1)[0]) != self.parameter_name
            ]
            query.append(urlencode({self.parameter_name: self.api_key}))
            request.url = urlunparse(parsed_url._replace(query="&".join(query)))
        elif self.key_location == KeyLocation.Header:
            if request.headers is None:
                request.headers = HeadersCollection()
            request.headers.add(self.parameter_name, self.api_key)
            option = request.request_options.get(AuthenticationHeaderOption.get_key())
            if isinstance(option, AuthenticationHeaderOption):
                option.header_names.add(self.parameter_name.lower())
            else:
                request.add_request_options([AuthenticationHeaderOption({self.parameter_name})])
