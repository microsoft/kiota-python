# ------------------------------------
# Copyright (c) Microsoft Corporation. All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------
from typing import Optional

import httpx

from .compression_handler import _body_for_uncompressed_retry
from .middleware import REQUEST_OPTIONS_KEY, BaseMiddleware
from .options import SunsetHandlerOption

SUNSET_KEY = "com.microsoft.kiota.handler.sunset.enable"
SUNSET_EVENT = "com.microsoft.kiota.sunset_header_received"


class SunsetHandler(BaseMiddleware):
    """Report API retirement notices without consuming the response body."""

    def __init__(self, options: Optional[SunsetHandlerOption] = None) -> None:
        super().__init__()
        self.options = options if options is not None else SunsetHandlerOption()

    async def send(
        self, request: httpx.Request, transport: httpx.AsyncBaseTransport
    ) -> httpx.Response:
        if request is None:
            raise TypeError("request cannot be null")

        # The last middleware removes the request options before sending.
        options = request.extensions.get(REQUEST_OPTIONS_KEY) or {}
        override = options.get(SunsetHandlerOption.get_key())
        current = override if isinstance(override, SunsetHandlerOption) else self.options
        if not current.enabled:
            return await super().send(request, transport)

        span = self._create_observability_span(request, "SunsetHandler_send")
        try:
            span.set_attribute(SUNSET_KEY, True)
            response = await super().send(request, transport)
            sunset = response.headers.get("Sunset")
            if sunset and span.is_recording():
                # The uncompressed replay re-enters this handler for the same hop.
                if _body_for_uncompressed_retry(request, response) is not None:
                    return response
                attributes = {"sunset_date": sunset}
                for link in response.links.values():
                    if "sunset" in link.get("rel", "").lower().split() and link.get("url"):
                        attributes["sunset_link"] = link["url"]
                        break
                span.add_event(SUNSET_EVENT, attributes)
            return response
        finally:
            span.end()
