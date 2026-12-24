from collections.abc import Sequence

import httpx

from .middleware import (
    CLAIMS_REPLAY_INSPECTION_KEY,
    REQUEST_OPTIONS_KEY,
    InspectRequest,
    MiddlewarePipeline,
    _send_with_response_request,
)

RESPONSE_REQUEST_URL_KEY = "kiota_response_request_url"
CLAIMS_REPLAY_KEY = "kiota_claims_replay"


class AsyncKiotaTransport(httpx.AsyncBaseTransport):
    """A custom transport that implements Kiota middleware functionality
    """

    def __init__(self, transport: httpx.AsyncBaseTransport, pipeline: MiddlewarePipeline) -> None:
        self.transport = transport
        self.pipeline = pipeline

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        if request.extensions.get(CLAIMS_REPLAY_KEY):
            # The challenged request already passed through the middleware pipeline.
            wrappers: Sequence[InspectRequest] = request.extensions.pop(
                CLAIMS_REPLAY_INSPECTION_KEY, ()
            )

            async def send(current: httpx.Request, index: int = 0) -> httpx.Response:
                if index < len(wrappers):
                    return await wrappers[index](current, lambda req: send(req, index + 1))
                current.extensions.pop(REQUEST_OPTIONS_KEY, None)
                return await _send_with_response_request(self.transport, current)

            return await send(request)
        if self.pipeline:
            response = await self.pipeline.send(request)
            if response.status_code == 401 and RESPONSE_REQUEST_URL_KEY not in response.extensions:
                # Save the request before HTTPX replaces it. Keep any inner transport's result.
                try:
                    response.extensions[RESPONSE_REQUEST_URL_KEY] = response.request.url
                except RuntimeError:
                    response.extensions[RESPONSE_REQUEST_URL_KEY] = None
            return response

        return await _send_with_response_request(self.transport, request)

    async def aclose(self) -> None:
        """Close the wrapped transport."""
        await self.transport.aclose()
