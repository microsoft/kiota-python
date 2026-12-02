from datetime import datetime, timedelta, timezone
from email.utils import format_datetime, formatdate
from time import time

import pytest

import httpx
from kiota_http.middleware import (
    PARENT_SPAN_KEY,
    REQUEST_OPTIONS_KEY,
    MiddlewarePipeline,
    RedirectHandler,
    RetryHandler,
    UserAgentHandler,
)
from kiota_http.middleware import middleware as middleware_module
from kiota_http.middleware import retry_handler as retry_handler_module
from kiota_http.middleware.options import RetryHandlerOption

BASE_URL = 'https://httpbin.org'
RETRY_AFTER = "Retry-After"
RETRY_ATTEMPT = "Retry-Attempt"
GATEWAY_TIMEOUT = 504
SERVICE_UNAVAILABLE = 503
TOO_MANY_REQUESTS = 429


def test_no_config():
    """
    Test that default values are used if no custom confguration is passed
    """
    options = RetryHandlerOption()
    retry_handler = RetryHandler()
    assert retry_handler.options.max_retry == options.max_retry
    assert retry_handler.options.max_delay == options.max_delay
    assert retry_handler.allowed_methods == frozenset(
        ['HEAD', 'GET', 'PUT', 'POST', 'PATCH', 'DELETE', 'OPTIONS', 'QUERY']
    )
    assert retry_handler.respect_retry_after_header


def test_custom_options():
    """
    Test that default configuration is overrriden if custom configuration is provided
    """
    options = RetryHandlerOption(100, 1, False)
    retry_handler = RetryHandler(options)

    assert retry_handler.options.max_retry == 1
    assert retry_handler.options.max_delay == 100
    assert not retry_handler.options.should_retry


def test_method_retryable_with_valid_method():
    """
    Test if method is retryable with a retryable request method.
    """
    request = httpx.Request('GET', BASE_URL)
    retry_handler = RetryHandler()
    assert retry_handler._is_method_retryable(request)


def test_should_retry_valid():
    """
    Test the should_retry method with a valid HTTP method and response code
    """
    request = httpx.Request('GET', BASE_URL)
    response = httpx.Response(SERVICE_UNAVAILABLE)

    retry_handler = RetryHandler()
    assert retry_handler.should_retry(
        request,
        retry_handler.options,
        response,
    )


def test_should_retry_invalid():
    """
    Test the should_retry method with an invalid HTTP response code
    """
    request = httpx.Request('GET', BASE_URL)
    response = httpx.Response(502)

    retry_handler = RetryHandler()

    assert not retry_handler.should_retry(request, retry_handler.options, response)


def test_is_request_payload_buffered_valid():
    """
    Test for _is_request_payload_buffered helper method.
    Should return true request payload is buffered/rewindable.
    """
    request = httpx.Request('GET', BASE_URL)

    retry_handler = RetryHandler()

    assert retry_handler._is_request_payload_buffered(request)


def test_is_request_payload_buffered_invalid():
    """
    Test for _is_request_payload_buffered helper method.
    Should return false if request payload is forward streamed.
    """
    request = httpx.Request('POST', BASE_URL, headers={'Content-Type': "application/octet-stream"})

    retry_handler = RetryHandler()

    assert not retry_handler._is_request_payload_buffered(request)


def test_check_retry_valid():
    """
    Test that a retry is valid if the maximum number of retries has not been reached
    """
    retry_handler = RetryHandler()

    assert retry_handler.check_retry_valid(0, retry_handler.options)


def test_check_retry_valid_no_retries():
    """
    Test that a retry is not valid if maximum number of retries has been reached
    """
    options = RetryHandlerOption()
    options.max_retry = 2
    retry_handler = RetryHandler(options)

    assert not retry_handler.check_retry_valid(2, retry_handler.options)


def test_get_retry_after():
    """
    Test the _get_retry_after method with an integer value for retry header.
    """
    response = httpx.Response(SERVICE_UNAVAILABLE, headers={RETRY_AFTER: "120"})
    retry_handler = RetryHandler()

    assert retry_handler._get_retry_after(response) == 120


def test_get_retry_after_no_header():
    """
    Test the _get_retry_after method with no Retry-After header.
    """
    response = httpx.Response(SERVICE_UNAVAILABLE)

    retry_handler = RetryHandler()

    assert retry_handler._get_retry_after(response) is None


def test_get_retry_after_string_with_comma():
    """
    Test the _get_retry_after method with string 30,120 as Retry-After value.
    """
    response = httpx.Response(TOO_MANY_REQUESTS, headers={RETRY_AFTER: f'30,120'})

    retry_handler = RetryHandler()
    assert retry_handler._get_retry_after(response) == 30


def test_get_retry_after_http_date():
    """
    Test the _get_retry_after method with a http date as Retry-After value.
    """
    timevalue = time() + 120
    http_date = formatdate(timeval=timevalue, localtime=False, usegmt=True)
    response = httpx.Response(SERVICE_UNAVAILABLE, headers={RETRY_AFTER: f'{http_date}'})

    retry_handler = RetryHandler()
    assert retry_handler._get_retry_after(response) < 120


@pytest.mark.parametrize("offset_minutes", [-420, 0, 330])
@pytest.mark.parametrize("seconds", [-120, 120])
@pytest.mark.parametrize("date_format", ["IMF-fixdate", "RFC850", "asctime"])
def test_get_delay_time_http_dates_use_utc(monkeypatch, offset_minutes, seconds, date_format):
    now = datetime(2026, 12, 1, 12, 0, tzinfo=timezone.utc)
    local_timezone = timezone(timedelta(minutes=offset_minutes))

    class FixedDatetime(datetime):

        @classmethod
        def now(cls, tz=None):
            if tz is None:
                return now.astimezone(local_timezone).replace(tzinfo=None)
            return now.astimezone(tz)

    monkeypatch.setattr(retry_handler_module.datetime, "datetime", FixedDatetime)
    deadline = now + timedelta(seconds=seconds)
    headers = {
        "IMF-fixdate": format_datetime(deadline, usegmt=True),
        "RFC850": deadline.strftime("%A, %d-%b-%y %H:%M:%S GMT"),
        "asctime": deadline.strftime("%a %b %d %H:%M:%S %Y"),
    }
    response = httpx.Response(SERVICE_UNAVAILABLE, headers={RETRY_AFTER: headers[date_format]})
    delay = RetryHandler().get_delay_time(0, response)
    if seconds > 0:
        assert delay == seconds
    else:
        assert 0 <= delay < 10


@pytest.mark.asyncio
async def test_ok_response_not_retried():
    """Test that a 200 response is not retried"""

    def request_handler(request: httpx.Request):
        return httpx.Response(200, )

    handler = RetryHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request
    assert resp.request == request
    assert RETRY_ATTEMPT not in resp.request.headers


@pytest.mark.asyncio
async def test_retries_valid():
    """Test that a valid response is retried"""

    def request_handler(request: httpx.Request):
        if RETRY_ATTEMPT in request.headers:
            return httpx.Response(200, )
        return httpx.Response(SERVICE_UNAVAILABLE, )

    handler = RetryHandler()
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert RETRY_ATTEMPT in resp.request.headers
    assert resp.request.headers[RETRY_ATTEMPT] == '1'


@pytest.mark.asyncio
async def test_query_request_is_retried():
    """Test that a QUERY request with a body is retried"""

    def request_handler(request: httpx.Request):
        if RETRY_ATTEMPT in request.headers:
            return httpx.Response(200, )
        return httpx.Response(SERVICE_UNAVAILABLE, )

    handler = RetryHandler()
    request = httpx.Request('QUERY', BASE_URL, content=b'select *')
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 200
    assert resp.request.method == 'QUERY'
    assert resp.request.headers[RETRY_ATTEMPT] == '1'


@pytest.mark.asyncio
async def test_should_retry_false():
    """Test that a request is not retried if should_retry is set to False"""

    def request_handler(request: httpx.Request):
        if RETRY_ATTEMPT in request.headers:
            return httpx.Response(200, )
        return httpx.Response(TOO_MANY_REQUESTS, )

    handler = RetryHandler(RetryHandlerOption(10, 1, False))
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == TOO_MANY_REQUESTS
    assert RETRY_ATTEMPT not in resp.request.headers


@pytest.mark.asyncio
async def test_returns_same_status_code_if_delay_greater_than_max_delay():
    """Test that a request is delayed based on the Retry-After header"""

    def request_handler(request: httpx.Request):
        if RETRY_ATTEMPT in request.headers:
            return httpx.Response(200, )
        return httpx.Response(
            TOO_MANY_REQUESTS,
            headers={RETRY_AFTER: "200"},  # value exceeds max delay of 180 secs
        )

    # Retry-after value takes precedence over the RetryHandlerOption value specified here
    handler = RetryHandler(RetryHandlerOption(10, 1, True))
    request = httpx.Request(
        'GET',
        BASE_URL,
    )
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == 429
    assert RETRY_ATTEMPT not in resp.request.headers


@pytest.mark.asyncio
@pytest.mark.parametrize("stale_attempt", ["5", "not-a-number"])
async def test_retry_budget_does_not_depend_on_the_incoming_header(stale_attempt):
    attempts = []

    def request_handler(request: httpx.Request):
        attempts.append(request.headers[RETRY_ATTEMPT])
        return httpx.Response(TOO_MANY_REQUESTS)

    handler = RetryHandler(RetryHandlerOption(max_retries=1))
    handler.backoff_max = 0
    request = httpx.Request('GET', BASE_URL, headers={RETRY_ATTEMPT: stale_attempt})
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == TOO_MANY_REQUESTS
    assert attempts == [stale_attempt, '1']


@pytest.mark.asyncio
async def test_retry_options_apply_per_request():
    """Test that a request options are applied per request"""

    def request_handler(request: httpx.Request):
        if "request_1" in request.headers:
            return httpx.Response(SERVICE_UNAVAILABLE, )
        return httpx.Response(GATEWAY_TIMEOUT, )

    handler = RetryHandler(RetryHandlerOption(10, 2, True))

    # Requet 1
    request = httpx.Request('GET', BASE_URL, headers={"request_1": "request_1_header"})
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == SERVICE_UNAVAILABLE
    assert 'request_1' in resp.request.headers
    assert resp.request.headers[RETRY_ATTEMPT] == '2'

    # Request 2
    request = httpx.Request('GET', BASE_URL, headers={"request_2": "request_2_header"})
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)
    assert resp.status_code == GATEWAY_TIMEOUT
    assert 'request_2' in resp.request.headers
    assert resp.request.headers[RETRY_ATTEMPT] == '2'


@pytest.mark.asyncio
async def test_retried_responses_are_closed():
    """Discarded retry responses are closed so their connection is released."""
    responses = []

    async def body():
        yield b'{}'

    statuses = [TOO_MANY_REQUESTS, TOO_MANY_REQUESTS, 200]

    def request_handler(request: httpx.Request):
        status = statuses.pop(0)
        headers = {RETRY_AFTER: '0'} if status == TOO_MANY_REQUESTS else {}
        response = httpx.Response(status, headers=headers, content=body())
        responses.append(response)
        return response

    handler = RetryHandler(RetryHandlerOption(delay=0, max_retries=2))
    request = httpx.Request('GET', BASE_URL)
    mock_transport = httpx.MockTransport(request_handler)
    resp = await handler.send(request, mock_transport)

    assert resp.status_code == 200
    # the two retried responses are closed, releasing their connections
    assert responses[0].is_closed and responses[1].is_closed
    # the returned response is left open for the caller to read
    assert not responses[2].is_closed


@pytest.mark.asyncio
async def test_retry_spans_end(span_exporter):

    def request_handler(request: httpx.Request):
        if RETRY_ATTEMPT in request.headers:
            return httpx.Response(200)
        return httpx.Response(SERVICE_UNAVAILABLE)

    async with httpx.MockTransport(request_handler) as transport:
        await RetryHandler(RetryHandlerOption(delay=0)
                           ).send(httpx.Request("GET", BASE_URL), transport)
    assert [span.name for span in span_exporter.get_finished_spans()] == [
        "RetryHandler_send", "RetryHandler_send - attempt 0", "RetryHandler_send - attempt 1"
    ]


def test_default_options_are_not_shared():
    first, second = RetryHandler(), RetryHandler()
    first.options.max_retry = 7
    assert second.options.max_retry == RetryHandlerOption.DEFAULT_MAX_RETRIES


def test_get_delay_time_without_response():
    delay = RetryHandler().get_delay_time(1, delay=0)
    assert 0.5 <= delay <= 1.5


def test_get_retry_after_invalid_value():
    response = httpx.Response(SERVICE_UNAVAILABLE, headers={RETRY_AFTER: "soon"})
    assert RetryHandler()._get_retry_after(response) is None


@pytest.mark.asyncio
async def test_retry_503_to_200_preserves_parent_span_across_attempts_and_downstream_spans(
    span_exporter
):
    """
    Ensure RetryHandler preserves the request-local parent span across 503->200
    retries for both attempt spans and rerun downstream middleware spans without
    mutating shared middleware instances.
    """
    attempts = 0

    def request_handler(request: httpx.Request):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return httpx.Response(SERVICE_UNAVAILABLE)
        return httpx.Response(200)

    retry_handler = RetryHandler(RetryHandlerOption(delay=0.0, max_retries=2))
    retry_handler.backoff_factor = 0.0
    retry_handler.backoff_max = 0

    user_agent_handler = UserAgentHandler()

    pipeline = MiddlewarePipeline(httpx.MockTransport(request_handler))
    pipeline.add_middleware(retry_handler)
    pipeline.add_middleware(user_agent_handler)

    with middleware_module.tracer.start_as_current_span("explicit-parent-span") as parent_span:
        pass

    request = httpx.Request(
        "GET",
        BASE_URL,
        extensions={REQUEST_OPTIONS_KEY: {
            "parent_span": parent_span
        }},
    )

    response = await pipeline.send(request)

    assert response.status_code == 200
    assert attempts == 2
    assert retry_handler.parent_span is None
    assert user_agent_handler.parent_span is None

    spans = span_exporter.get_finished_spans()
    expected_parent_id = parent_span.get_span_context().span_id

    attempt_0 = next(s for s in spans if s.name == "RetryHandler_send - attempt 0")
    attempt_1 = next(s for s in spans if s.name == "RetryHandler_send - attempt 1")
    assert attempt_0.parent.span_id == expected_parent_id
    assert attempt_1.parent.span_id == expected_parent_id

    ua_spans = [s for s in spans if s.name == "UserAgentHandler_send"]
    assert len(ua_spans) == 2
    for ua_span in ua_spans:
        assert ua_span.parent.span_id == expected_parent_id


def _status_sequence_transport(status_codes, methods):
    """Answers each request with the next status code and records its method."""
    remaining = list(status_codes)

    def request_handler(request: httpx.Request):
        methods.append(request.method)
        return httpx.Response(remaining.pop(0) if remaining else 200)

    return httpx.MockTransport(request_handler)


@pytest.fixture
def no_retry_delay(monkeypatch):
    """Skips the wait between retries so the tests run quickly."""
    monkeypatch.setattr(RetryHandler, "get_delay_time", lambda self, *args, **kwargs: 0)


def test_retry_unprocessed_mutations_only_defaults_to_false():
    assert not RetryHandlerOption().retry_unprocessed_mutations_only
    assert RetryHandlerOption(
        retry_unprocessed_mutations_only=True
    ).retry_unprocessed_mutations_only


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["POST", "PATCH"])
async def test_non_idempotent_request_retried_on_gateway_timeout_by_default(method, no_retry_delay):
    methods = []
    handler = RetryHandler()
    request = httpx.Request(method, BASE_URL, json={"message": "hello"})

    resp = await handler.send(request, _status_sequence_transport([GATEWAY_TIMEOUT, 200], methods))

    assert resp.status_code == 200
    assert len(methods) == 2


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["POST", "PATCH", "post"])
async def test_non_idempotent_request_not_retried_on_gateway_timeout_when_enabled(
    method, no_retry_delay
):
    methods = []
    handler = RetryHandler(RetryHandlerOption(retry_unprocessed_mutations_only=True))
    request = httpx.Request(method, BASE_URL, json={"message": "hello"})

    resp = await handler.send(request, _status_sequence_transport([GATEWAY_TIMEOUT, 200], methods))

    assert resp.status_code == GATEWAY_TIMEOUT
    assert len(methods) == 1


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["POST", "PATCH"])
@pytest.mark.parametrize("status_code", [TOO_MANY_REQUESTS, SERVICE_UNAVAILABLE])
async def test_non_idempotent_request_retried_when_not_processed_and_enabled(
    method, status_code, no_retry_delay
):
    methods = []
    handler = RetryHandler(RetryHandlerOption(retry_unprocessed_mutations_only=True))
    request = httpx.Request(method, BASE_URL, json={"message": "hello"})

    resp = await handler.send(request, _status_sequence_transport([status_code, 200], methods))

    assert resp.status_code == 200
    assert len(methods) == 2


@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE", "QUERY"])
async def test_idempotent_request_retried_on_gateway_timeout_when_enabled(method, no_retry_delay):
    methods = []
    handler = RetryHandler(RetryHandlerOption(retry_unprocessed_mutations_only=True))
    request = httpx.Request(method, BASE_URL)

    resp = await handler.send(request, _status_sequence_transport([GATEWAY_TIMEOUT, 200], methods))

    assert resp.status_code == 200
    assert len(methods) == 2


@pytest.mark.asyncio
async def test_non_idempotent_request_stops_when_a_later_response_leaves_outcome_unknown(
    no_retry_delay
):
    methods = []
    handler = RetryHandler(RetryHandlerOption(retry_unprocessed_mutations_only=True))
    request = httpx.Request("POST", BASE_URL, json={"message": "hello"})

    resp = await handler.send(
        request, _status_sequence_transport([SERVICE_UNAVAILABLE, GATEWAY_TIMEOUT, 200], methods)
    )

    assert resp.status_code == GATEWAY_TIMEOUT
    assert len(methods) == 2


@pytest.mark.asyncio
async def test_retry_unprocessed_mutations_only_honoured_from_request_option(no_retry_delay):
    methods = []
    handler = RetryHandler()
    request_option = RetryHandlerOption(retry_unprocessed_mutations_only=True)
    request = httpx.Request(
        "POST",
        BASE_URL,
        json={"message": "hello"},
        extensions={REQUEST_OPTIONS_KEY: {
            RetryHandlerOption.get_key(): request_option
        }},
    )

    resp = await handler.send(request, _status_sequence_transport([GATEWAY_TIMEOUT, 200], methods))

    assert resp.status_code == GATEWAY_TIMEOUT
    assert len(methods) == 1


def _redirect_then_status_transport(redirect_status, final_statuses, calls):
    """Redirects the first request to /redirected, then answers with each final status."""
    remaining = list(final_statuses)

    def request_handler(request: httpx.Request):
        calls.append(request.method)
        if request.url.path != "/redirected":
            return httpx.Response(redirect_status, headers={"Location": f"{BASE_URL}/redirected"})
        return httpx.Response(remaining.pop(0) if remaining else 200)

    return httpx.MockTransport(request_handler)


@pytest.mark.asyncio
async def test_post_redirected_to_get_is_retried_when_enabled(no_retry_delay):
    calls = []
    pipeline = MiddlewarePipeline(
        _redirect_then_status_transport(303, [GATEWAY_TIMEOUT, 200], calls)
    )
    pipeline.add_middleware(RedirectHandler())
    pipeline.add_middleware(RetryHandler(RetryHandlerOption(retry_unprocessed_mutations_only=True)))
    request = httpx.Request("POST", f"{BASE_URL}/send", json={"message": "hello"})

    resp = await pipeline.send(request)

    assert resp.status_code == 200
    assert calls == ["POST", "GET", "GET"]


@pytest.mark.asyncio
async def test_post_redirected_as_post_is_not_retried_with_request_option(no_retry_delay):
    calls = []
    pipeline = MiddlewarePipeline(
        _redirect_then_status_transport(307, [GATEWAY_TIMEOUT, 200], calls)
    )
    pipeline.add_middleware(RedirectHandler())
    pipeline.add_middleware(RetryHandler())
    request = httpx.Request(
        "POST",
        f"{BASE_URL}/send",
        json={"message": "hello"},
        extensions={
            REQUEST_OPTIONS_KEY: {
                RetryHandlerOption.get_key():
                RetryHandlerOption(retry_unprocessed_mutations_only=True)
            }
        },
    )

    resp = await pipeline.send(request)

    assert resp.status_code == GATEWAY_TIMEOUT
    assert calls == ["POST", "POST"]
