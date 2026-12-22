import asyncio

import httpx
import pytest

from kiota_abstractions.authentication import ApiKeyAuthenticationProvider, KeyLocation
from kiota_abstractions.method import Method
from kiota_abstractions.request_information import RequestInformation

from kiota_http._exceptions import RedirectError
from kiota_http.httpx_request_adapter import HttpxRequestAdapter
from kiota_http.kiota_client_factory import KiotaClientFactory
from kiota_http.middleware import RedirectHandler
from kiota_http.middleware.options import RedirectHandlerOption

BASE_URL = 'https://example.com'
REDIRECT_URL = "https://example.com/foo"
LOCATION_HEADER: str = "Location"
AUTHORIZATION_HEADER: str = "Authorization"
MOVED_PERMANENTLY = 301
FOUND = 302
SEE_OTHER = 303
TEMPORARY_REDIRECT = 307
PERMANENT_REDIRECT = 308


@pytest.mark.asyncio
@pytest.mark.parametrize("scrub_sensitive_headers", [
    None,
    lambda request, original_url: None,
], ids=["default-scrubber", "custom-scrubber"])
@pytest.mark.parametrize("locations, expected_key_presence", [
    ([f"{BASE_URL}/next"], [True, True]),
    (["https://other.example.com/next"], [True, False]),
    (["https://example.com:8443/next"], [True, False]),
    (["http://example.com/next"], [True, False]),
    ([f"{BASE_URL}/next", "https://other.example.com/next", BASE_URL],
     [True, True, False, False]),
])
async def test_api_key_headers_respect_redirect_origin(
    locations, expected_key_presence, scrub_sensitive_headers
):
    requests = []

    def request_handler(request):
        requests.append(request)
        if len(requests) <= len(locations):
            return httpx.Response(302, headers={LOCATION_HEADER: locations[len(requests) - 1]})
        return httpx.Response(204)

    provider = ApiKeyAuthenticationProvider(
        KeyLocation.Header, "test_key_string", "X-Custom-Credential", ["example.com"]
    )
    options = RedirectHandlerOption(
        allow_redirect_on_scheme_change=True,
        scrub_sensitive_headers=scrub_sensitive_headers,
    )
    client = KiotaClientFactory.create_with_default_middleware(
        httpx.AsyncClient(transport=httpx.MockTransport(request_handler)),
        {RedirectHandlerOption.get_key(): options},
    )
    async with client:
        adapter = HttpxRequestAdapter(provider, http_client=client)
        request = RequestInformation(Method.GET)
        request.url = BASE_URL
        request.headers.add("X-Request-Id", "request-id")
        request.headers.add(AUTHORIZATION_HEADER, "Bearer test-token")
        request.headers.add("Cookie", "session=test-session")
        assert await adapter.send_no_response_content_async(request, None) is None

    if scrub_sensitive_headers is not None:
        expected_key_presence = [True] * len(requests)
    assert [str(request.url) for request in requests] == [BASE_URL, *locations]
    assert ["X-Custom-Credential" in request.headers for request in requests] == expected_key_presence
    assert [AUTHORIZATION_HEADER in request.headers for request in requests] == expected_key_presence
    assert ["Cookie" in request.headers for request in requests] == expected_key_presence
    assert requests[0].headers["X-Custom-Credential"] == "test_key_string"
    assert all(request.headers["X-Request-Id"] == "request-id" for request in requests)


@pytest.mark.asyncio
@pytest.mark.parametrize("redirects, should_redirect", [(0, True), (2, True), (1, False)])
async def test_redirect_spans_end(redirects, should_redirect, span_exporter):
    requests = []

    def request_handler(request):
        requests.append(request)
        if len(requests) <= redirects:
            return httpx.Response(302, headers={LOCATION_HEADER: f"/redirect/{len(requests)}"})
        return httpx.Response(200)

    options = RedirectHandlerOption()
    options.should_redirect = should_redirect
    async with httpx.MockTransport(request_handler) as transport:
        response = await RedirectHandler(options).send(httpx.Request("GET", BASE_URL), transport)

    attempts = redirects + 1 if should_redirect else 1
    assert len(requests) == attempts
    assert response.status_code == (200 if should_redirect else 302)
    spans = span_exporter.get_finished_spans()
    assert [span.name for span in spans] == ["RedirectHandler_send"] + [
        f"RedirectHandler_send - redirect {index}" for index in range(attempts)
    ]
    assert spans[-1].attributes["http.response.status_code"] == response.status_code


@pytest.mark.asyncio
async def test_redirect_limit_span_records_error_before_ending(span_exporter):
    options = RedirectHandlerOption()
    options.max_redirect = 1
    transport = httpx.MockTransport(
        lambda request: httpx.Response(302, headers={LOCATION_HEADER: "/next"})
    )
    async with transport:
        with pytest.raises(RedirectError, match="Too many redirects") as error:
            await RedirectHandler(options).send(httpx.Request("GET", BASE_URL), transport)

    spans = span_exporter.get_finished_spans()
    assert [span.name for span in spans] == [
        "RedirectHandler_send", "RedirectHandler_send - redirect 0",
        "RedirectHandler_send - redirect 1"
    ]
    assert spans[-1].events[0].name == "exception"
    assert spans[-1].events[0].attributes["exception.message"] == str(error.value)


@pytest.mark.asyncio
@pytest.mark.parametrize("error_type", [httpx.ReadError, asyncio.CancelledError])
async def test_redirect_span_ends_on_transport_failure(error_type, span_exporter):
    error = error_type("request interrupted")

    def request_handler(request):
        raise error

    async with httpx.MockTransport(request_handler) as transport:
        with pytest.raises(error_type) as raised:
            await RedirectHandler().send(httpx.Request("GET", BASE_URL), transport)
    assert raised.value is error
    assert [span.name for span in span_exporter.get_finished_spans()] == [
        "RedirectHandler_send", "RedirectHandler_send - redirect 0"
    ]


@pytest.fixture
def mock_redirect_handler():
    return RedirectHandler()


def test_no_config():
    """
    Test that default values are used if no custom confguration is passed
    """
    options = RedirectHandlerOption()
    handler = RedirectHandler()
    assert handler.options.should_redirect == options.should_redirect
    assert handler.options.max_redirect == options.max_redirect
    assert handler.redirect_on_status_codes == handler.DEFAULT_REDIRECT_STATUS_CODES


def test_custom_options():
    """
    Test that default configuration is overrriden if custom configuration is provided
    """
    options = RedirectHandlerOption()
    options.max_redirect = 3
    options.should_redirect = False

    handler = RedirectHandler(options)

    assert handler.options.max_redirect == 3
    assert not handler.options.should_redirect


def test_max_redirect_limits_are_enforced_by_the_constructor_and_the_setter():
    """A negative max_redirect is rejected by the setter as it is by the constructor, otherwise
    the handler's redirect loop never runs and send() fails with an UnboundLocalError."""
    with pytest.raises(ValueError, match="Negative value for max_redirect"):
        RedirectHandlerOption(max_redirect=-1)

    options = RedirectHandlerOption(max_redirect=2)
    with pytest.raises(ValueError, match="Negative value for max_redirect"):
        options.max_redirect = -1
    with pytest.raises(ValueError, match="Maximum value for max_redirect"):
        options.max_redirect = RedirectHandlerOption.MAX_MAX_REDIRECT + 1
    assert options.max_redirect == 2

    options.max_redirect = 0
    assert options.max_redirect == 0


def test_increment_redirects():
    """
    Tests that redirect are incremented
    """
    request = httpx.Request('GET', BASE_URL)
    response = httpx.Response(MOVED_PERMANENTLY, request=request)
    history = []

    handler = RedirectHandler()
    assert handler.increment(response, handler.options.max_redirect, history=history)


class SingleRedirectHandler(RedirectHandler):

    def increment(self, response, max_redirect, history):
        return len(history) == 0


class TrackingStream(httpx.AsyncByteStream):

    def __init__(self, close_error=None):
        self.closed = False
        self.close_error = close_error

    async def __aiter__(self):
        yield b"unread body"

    async def aclose(self):
        self.closed = True
        if self.close_error is not None:
            raise self.close_error


def redirect_response(stream, location="/next"):
    return httpx.Response(FOUND, headers={LOCATION_HEADER: location}, stream=stream)


def stream_transport(*responses):
    hops = iter(responses)
    return httpx.MockTransport(lambda request: next(hops))


@pytest.mark.asyncio
@pytest.mark.parametrize("limit, close_error", [(0, None), (2, None), (0, OSError("close failed"))])
async def test_redirect_stream_closed_at_limit(limit, close_error):
    streams = [TrackingStream() for _ in range(limit)] + [TrackingStream(close_error)]
    handler = RedirectHandler(RedirectHandlerOption(max_redirect=limit))
    async with stream_transport(*(redirect_response(stream) for stream in streams)) as transport:
        with pytest.raises(RedirectError, match="Too many redirects"):
            await handler.send(httpx.Request("GET", BASE_URL), transport)
    assert all(stream.closed for stream in streams)


@pytest.mark.asyncio
@pytest.mark.parametrize("location, message", [
    ("http://example.com/next", "changing schemes"),
    ("https://example.com:invalid/next", "Invalid URL in location header"),
])
async def test_redirect_stream_closed_for_invalid_location(location, message):
    stream = TrackingStream()
    async with stream_transport(redirect_response(stream, location)) as transport:
        with pytest.raises(Exception, match=message):
            await RedirectHandler().send(httpx.Request("GET", BASE_URL), transport)
    assert stream.closed


@pytest.mark.asyncio
@pytest.mark.parametrize("error, close_error", [
    (RuntimeError("scrub failed"), None),
    (RuntimeError("scrub failed"), asyncio.CancelledError()),
    (asyncio.CancelledError(), OSError("close failed")),
])
async def test_redirect_stream_closed_on_scrubber_error(error, close_error):
    def scrub(request, url):
        raise error

    stream = TrackingStream(close_error)
    handler = RedirectHandler(RedirectHandlerOption(scrub_sensitive_headers=scrub))
    async with stream_transport(redirect_response(stream)) as transport:
        with pytest.raises(type(error)) as raised:
            await handler.send(httpx.Request("GET", BASE_URL), transport)
    assert raised.value is error
    assert stream.closed


@pytest.mark.asyncio
@pytest.mark.parametrize("handler, statuses", [
    (RedirectHandler(), [FOUND, 200]),
    (RedirectHandler(RedirectHandlerOption(should_redirect=False)), [FOUND]),
    (SingleRedirectHandler(), [FOUND, FOUND]),
], ids=["followed", "disabled", "stopped-by-increment"])
async def test_redirect_stream_returned_open(handler, statuses):
    streams = [TrackingStream() for _ in statuses]
    responses = [
        redirect_response(stream) if status == FOUND else httpx.Response(status, stream=stream)
        for status, stream in zip(statuses, streams)
    ]
    async with stream_transport(*responses) as transport:
        response = await handler.send(httpx.Request("GET", BASE_URL), transport)
        assert response is responses[-1]
        assert all(stream.closed for stream in streams[:-1])
        assert not streams[-1].closed
        assert await response.aread() == b"unread body"


@pytest.mark.asyncio
async def test_redirect_stream_close_error_propagates_when_following():
    error = OSError("close failed")
    stream = TrackingStream(error)
    async with stream_transport(redirect_response(stream)) as transport:
        with pytest.raises(OSError) as raised:
            await RedirectHandler().send(httpx.Request("GET", BASE_URL), transport)
    assert raised.value is error
    assert stream.closed


@pytest.mark.asyncio
async def test_increment_override_stops_redirects():
    requests = []

    def request_handler(request):
        requests.append(request)
        return httpx.Response(FOUND, headers={LOCATION_HEADER: f"/redirect/{len(requests)}"})

    async with httpx.MockTransport(request_handler) as transport:
        response = await SingleRedirectHandler().send(httpx.Request("GET", BASE_URL), transport)

    assert response.status_code == FOUND
    assert [request.url.path for request in requests] == ["/", "/redirect/1"]


def test_same_origin(mock_redirect_handler):
    origin1 = httpx.URL(BASE_URL)
    origin2 = httpx.URL(f"{BASE_URL}:443")
    assert mock_redirect_handler._same_origin(origin1, origin2)


def test_not_same_origin(mock_redirect_handler):
    origin1 = httpx.URL(BASE_URL)
    origin2 = httpx.URL("HTTP://EXAMPLE.COM")
    assert not mock_redirect_handler._same_origin(origin1, origin2)


def test_not_same_origin_different_port(mock_redirect_handler):
    origin1 = httpx.URL(BASE_URL)
    origin2 = httpx.URL(f"{BASE_URL}:8443")
    assert not mock_redirect_handler._same_origin(origin1, origin2)


@pytest.mark.asyncio
async def test_redirect_to_different_port_updates_host_header():
    """Test that if a request is redirected to a different port on the same host,
    the Host header is updated with the new port."""

    redirect_target = "https://example.com:8443/foo"

    def request_handler(request: httpx.Request):
        if str(request.url) == redirect_target:
            return httpx.Response(200)
        return httpx.Response(
            FOUND,
            headers={LOCATION_HEADER: redirect_target},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        "GET",
        BASE_URL,
        headers={"Host": "example.com"},
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert resp.request.url == redirect_target
    assert resp.request.headers["Host"] == "example.com:8443" 




@pytest.mark.asyncio
async def test_ok_response_not_redirected():
    """Test that a 200 response is not redirected"""

    def request_handler(request: httpx.Request):
        return httpx.Response(200, )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request
    assert resp.request == request


@pytest.mark.asyncio
async def test_redirects_valid():
    """Test that a valid response is redirected"""

    def request_handler(request: httpx.Request):
        if request.url == REDIRECT_URL:
            return httpx.Response(200, )
        return httpx.Response(
            MOVED_PERMANENTLY,
            headers={LOCATION_HEADER: REDIRECT_URL},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert resp.request.method == request.method
    assert resp.request.url == REDIRECT_URL


@pytest.mark.asyncio
async def test_query_redirect_with_302_preserves_method_and_body():
    """Test that a QUERY request keeps its method and body on a 302 redirect (RFC 10008)"""

    def request_handler(request: httpx.Request):
        if request.url == REDIRECT_URL:
            return httpx.Response(200, )
        return httpx.Response(
            FOUND,
            headers={LOCATION_HEADER: REDIRECT_URL},
        )

    handler = RedirectHandler()
    request = httpx.Request('QUERY', BASE_URL, content=b'select *')
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request.method == 'QUERY'
    assert resp.request.read() == b'select *'


@pytest.mark.asyncio
async def test_redirect_to_different_host_removes_auth_header():
    """Test that if a request is redirected to a different host,
    the Authorization header is removed"""

    def request_handler(request: httpx.Request):
        if request.url == "https://httpbin.org":
            return httpx.Response(200, )
        return httpx.Response(
            FOUND,
            headers={LOCATION_HEADER: "https://httpbin.org"},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={AUTHORIZATION_HEADER: "Bearer token"},
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert resp.request.method == request.method
    assert resp.request.url == "https://httpbin.org"
    assert AUTHORIZATION_HEADER not in resp.request.headers


@pytest.mark.asyncio
async def test_redirect_on_scheme_change_disabled():
    """Test that a request is not redirected if the scheme changes and
    allow_redirect_on_scheme_change is set to False"""

    def request_handler(request: httpx.Request):
        if request.url == "http://example.com":
            return httpx.Response(200, )
        return httpx.Response(
            TEMPORARY_REDIRECT,
            headers={LOCATION_HEADER: "http://example.com"},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)

    with pytest.raises(Exception):
        await handler.send(request, mock_transport)


@pytest.mark.asyncio
async def test_redirect_on_scheme_change_removes_auth_header():
    """Test that if a request is redirected to a different scheme,
    the Authorization header is removed"""

    def request_handler(request: httpx.Request):
        if request.url == "http://example.com":
            return httpx.Response(200, )
        return httpx.Response(
            TEMPORARY_REDIRECT,
            headers={LOCATION_HEADER: "http://example.com"},
        )

    handler = RedirectHandler(RedirectHandlerOption(allow_redirect_on_scheme_change=True))
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={AUTHORIZATION_HEADER: "Bearer token"},
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert AUTHORIZATION_HEADER not in resp.request.headers


@pytest.mark.asyncio
async def test_redirect_with_same_host_keeps_auth_header():
    """Test that if a request is redirected to the same host,
    the Authorization header is kept"""

    def request_handler(request: httpx.Request):
        if request.url == f"{BASE_URL}/foo":
            return httpx.Response(200, )
        return httpx.Response(
            TEMPORARY_REDIRECT,
            headers={LOCATION_HEADER: f"{BASE_URL}/foo"},
        )

    handler = RedirectHandler(RedirectHandlerOption(allow_redirect_on_scheme_change=True))
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={AUTHORIZATION_HEADER: "Bearer token"},
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert AUTHORIZATION_HEADER in resp.request.headers


@pytest.mark.asyncio
async def test_redirect_with_relative_url_keeps_host():
    """Test that if a request is redirected to a relative url,
    the host is kept"""

    def request_handler(request: httpx.Request):
        if request.url == f"{BASE_URL}/foo":
            return httpx.Response(200, )
        return httpx.Response(
            TEMPORARY_REDIRECT,
            headers={LOCATION_HEADER: "/foo"},
        )

    handler = RedirectHandler(RedirectHandlerOption(allow_redirect_on_scheme_change=True))
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={AUTHORIZATION_HEADER: "Bearer token"},
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert AUTHORIZATION_HEADER in resp.request.headers
    assert resp.request.url == f"{BASE_URL}/foo"


@pytest.mark.asyncio
async def test_max_redirects_exceeded():
    """Test that if the maximum number of redirects is exceeded, an exception is raised"""

    def request_handler(request: httpx.Request):
        if request.url == f"{BASE_URL}/foo":
            return httpx.Response(
                TEMPORARY_REDIRECT,
                headers={LOCATION_HEADER: "/bar"},
            )
        return httpx.Response(
            TEMPORARY_REDIRECT,
            headers={LOCATION_HEADER: "/foo"},
        )

    handler = RedirectHandler(RedirectHandlerOption(allow_redirect_on_scheme_change=True))
    request = httpx.Request(
        'GET',
        f"{BASE_URL}/foo",
        headers={AUTHORIZATION_HEADER: "Bearer token"},
    )
    mock_transport = httpx.MockTransport(request_handler)
    with pytest.raises(Exception) as e:
        await handler.send(request, mock_transport)
    assert "Too many redirects" in str(e.value)


@pytest.mark.asyncio
async def test_redirect_cross_host_removes_auth_and_cookie():
    """Test that cross-host redirects remove both Authorization and Cookie headers"""

    def request_handler(request: httpx.Request):
        if request.url == "https://other.example.com/api":
            return httpx.Response(200, )
        return httpx.Response(
            MOVED_PERMANENTLY,
            headers={LOCATION_HEADER: "https://other.example.com/api"},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET"
        },
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert AUTHORIZATION_HEADER not in resp.request.headers
    assert "Cookie" not in resp.request.headers


@pytest.mark.asyncio
async def test_redirect_scheme_change_removes_auth_and_cookie():
    """Test that scheme changes remove both Authorization and Cookie headers"""

    def request_handler(request: httpx.Request):
        if request.url == "http://example.com/api":
            return httpx.Response(200, )
        return httpx.Response(
            MOVED_PERMANENTLY,
            headers={LOCATION_HEADER: "http://example.com/api"},
        )

    handler = RedirectHandler(RedirectHandlerOption(allow_redirect_on_scheme_change=True))
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET"
        },
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert AUTHORIZATION_HEADER not in resp.request.headers
    assert "Cookie" not in resp.request.headers


@pytest.mark.asyncio
async def test_redirect_same_host_and_scheme_keeps_all_headers():
    """Test that same-host and same-scheme redirects keep Authorization and Cookie headers"""

    def request_handler(request: httpx.Request):
        if request.url == f"{BASE_URL}/v2/api":
            return httpx.Response(200, )
        return httpx.Response(
            MOVED_PERMANENTLY,
            headers={LOCATION_HEADER: f"{BASE_URL}/v2/api"},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        f"{BASE_URL}/v1/api",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET"
        },
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert AUTHORIZATION_HEADER in resp.request.headers
    assert resp.request.headers[AUTHORIZATION_HEADER] == "Bearer token"
    assert "Cookie" in resp.request.headers
    assert resp.request.headers["Cookie"] == "session=SECRET"


@pytest.mark.asyncio
async def test_redirect_with_different_port_removes_auth_and_cookie():
    """Test that redirects to a different port remove Authorization and Cookie headers"""

    def request_handler(request: httpx.Request):
        if request.url == "http://example.org:9090/bar":
            return httpx.Response(200, )
        return httpx.Response(
            MOVED_PERMANENTLY,
            headers={LOCATION_HEADER: "http://example.org:9090/bar"},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        "http://example.org:8080/foo",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET"
        },
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert AUTHORIZATION_HEADER not in resp.request.headers
    assert "Cookie" not in resp.request.headers


@pytest.mark.asyncio
async def test_redirect_with_same_port_keeps_auth_and_cookie():
    """Test that redirects to the same port keep Authorization and Cookie headers"""

    def request_handler(request: httpx.Request):
        if request.url == "http://example.org:8080/bar":
            return httpx.Response(200, )
        return httpx.Response(
            FOUND,
            headers={LOCATION_HEADER: "http://example.org:8080/bar"},
        )

    handler = RedirectHandler()
    request = httpx.Request(
        'GET',
        "http://example.org:8080/foo",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET"
        },
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request != request
    assert AUTHORIZATION_HEADER in resp.request.headers
    assert resp.request.headers[AUTHORIZATION_HEADER] == "Bearer token"
    assert "Cookie" in resp.request.headers
    assert resp.request.headers["Cookie"] == "session=SECRET"


@pytest.mark.asyncio
async def test_redirect_with_custom_scrubber():
    """Test that custom scrubber can be provided and is used"""

    def custom_scrubber(new_request, original_url):
        # Custom logic: never remove headers
        pass

    def request_handler(request: httpx.Request):
        if request.url == "https://evil.attacker.com/steal":
            return httpx.Response(200, )
        return httpx.Response(
            MOVED_PERMANENTLY,
            headers={LOCATION_HEADER: "https://evil.attacker.com/steal"},
        )

    options = RedirectHandlerOption(scrub_sensitive_headers=custom_scrubber)
    handler = RedirectHandler(options)
    request = httpx.Request(
        'GET',
        BASE_URL,
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET"
        },
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    # Headers should be kept because custom scrubber doesn't remove them
    assert AUTHORIZATION_HEADER in resp.request.headers
    assert "Cookie" in resp.request.headers


def test_default_scrub_sensitive_headers_removes_on_host_change():
    """Test that default scrubber removes Authorization and Cookie when host changes"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    original_url = httpx.URL("https://example.com/v1/api")
    new_request = httpx.Request(
        "GET",
        "https://other.com/api",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET",
            "Content-Type": "application/json"
        }
    )

    default_scrub_sensitive_headers(new_request, original_url)

    assert AUTHORIZATION_HEADER not in new_request.headers
    assert "Cookie" not in new_request.headers
    assert "Content-Type" in new_request.headers  # Other headers should remain


def test_default_scrub_sensitive_headers_removes_on_scheme_change():
    """Test that default scrubber removes Authorization and Cookie when scheme changes"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    original_url = httpx.URL("https://example.com/v1/api")
    new_request = httpx.Request(
        "GET",
        "http://example.com/v1/api",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET",
            "Content-Type": "application/json"
        }
    )

    default_scrub_sensitive_headers(new_request, original_url)

    assert AUTHORIZATION_HEADER not in new_request.headers
    assert "Cookie" not in new_request.headers
    assert "Content-Type" in new_request.headers


def test_default_scrub_sensitive_headers_keeps_on_same_origin():
    """Test that default scrubber keeps headers when host and scheme are the same"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    original_url = httpx.URL("https://example.com/v1/api")
    new_request = httpx.Request(
        "GET",
        "https://example.com/v2/api",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET",
            "Content-Type": "application/json"
        }
    )

    default_scrub_sensitive_headers(new_request, original_url)

    assert AUTHORIZATION_HEADER in new_request.headers
    assert "Cookie" in new_request.headers
    assert "Content-Type" in new_request.headers


def test_default_scrub_sensitive_headers_removes_on_port_change():
    """Test that default scrubber removes Authorization and Cookie when port changes"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    original_url = httpx.URL("http://example.org:8080/foo")
    new_request = httpx.Request(
        "GET",
        "http://example.org:9090/bar",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET",
            "Content-Type": "application/json"
        }
    )

    default_scrub_sensitive_headers(new_request, original_url)

    assert AUTHORIZATION_HEADER not in new_request.headers
    assert "Cookie" not in new_request.headers
    assert "Content-Type" in new_request.headers  # Other headers should remain


def test_default_scrub_sensitive_headers_keeps_on_same_port():
    """Test that default scrubber keeps headers when port is the same"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    original_url = httpx.URL("http://example.org:8080/foo")
    new_request = httpx.Request(
        "GET",
        "http://example.org:8080/bar",
        headers={
            AUTHORIZATION_HEADER: "Bearer token",
            "Cookie": "session=SECRET",
            "Content-Type": "application/json"
        }
    )

    default_scrub_sensitive_headers(new_request, original_url)

    assert AUTHORIZATION_HEADER in new_request.headers
    assert "Cookie" in new_request.headers
    assert "Content-Type" in new_request.headers


def test_default_scrub_sensitive_headers_handles_none_gracefully():
    """Test that default scrubber handles None/empty inputs gracefully"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    # Should not raise exceptions
    default_scrub_sensitive_headers(None, httpx.URL(BASE_URL))
    default_scrub_sensitive_headers(httpx.Request("GET", BASE_URL), None)


def test_custom_scrub_sensitive_headers():
    """Test that custom scrubber can be set on options"""
    def custom_scrubber(new_request, original_url):
        # Custom logic
        pass

    options = RedirectHandlerOption(scrub_sensitive_headers=custom_scrubber)
    assert options.scrub_sensitive_headers == custom_scrubber


def test_default_options_uses_default_scrubber():
    """Test that default options use the default scrubber"""
    from kiota_http.middleware.options.redirect_handler_option import default_scrub_sensitive_headers

    options = RedirectHandlerOption()
    assert options.scrub_sensitive_headers == default_scrub_sensitive_headers
