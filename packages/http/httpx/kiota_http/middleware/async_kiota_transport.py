import httpx

from .middleware import MiddlewarePipeline

RESPONSE_REQUEST_URL_KEY = "kiota_response_request_url"


class AsyncKiotaTransport(httpx.AsyncBaseTransport):
    """A custom transport that implements Kiota middleware functionality
    """

    def __init__(self, transport: httpx.AsyncBaseTransport, pipeline: MiddlewarePipeline) -> None:
        self.transport = transport
        self.pipeline = pipeline

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        if self.pipeline:
            response = await self.pipeline.send(request)
            if response.status_code == 401 and RESPONSE_REQUEST_URL_KEY not in response.extensions:
                # Save the request before HTTPX replaces it, without overwriting an inner transport's result.
                try:
                    response.extensions[RESPONSE_REQUEST_URL_KEY] = response.request.url
                except RuntimeError:
                    response.extensions[RESPONSE_REQUEST_URL_KEY] = None
            return response

        response = await self.transport.handle_async_request(request)
        return response

    async def aclose(self) -> None:
        """Close the wrapped transport."""
        await self.transport.aclose()
