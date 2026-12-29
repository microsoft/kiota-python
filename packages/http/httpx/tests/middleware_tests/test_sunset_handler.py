# ------------------------------------
# Copyright (c) Microsoft Corporation. All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------
import pytest

import httpx
from kiota_http.kiota_client_factory import KiotaClientFactory
from kiota_http.middleware import (
    REQUEST_OPTIONS_KEY,
    CompressionHandler,
    RedirectHandler,
    RetryHandler,
    SunsetHandler,
)
from kiota_http.middleware.options import SunsetHandlerOption

SUNSET_DATE = "Sat, 31 Dec 2033 23:59:59 GMT"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "link, expected_link",
    [
        (None, None),
        ('<https://example.org/next>; rel="next"', None),
        ('<https://example.org/info>; rel="sunset"', "https://example.org/info"),
        ('</next>; rel="next", </retirement>; rel="help Sunset"', "/retirement"),
    ],
)
async def test_default_pipeline_records_sunset(span_exporter, link, expected_link):
    headers = {"Sunset": SUNSET_DATE}
    if link:
        headers["Link"] = link
    response = httpx.Response(200, headers=headers, content=b"original")
    transport = httpx.MockTransport(lambda request: response)
    pipeline = KiotaClientFactory.create_middleware_pipeline(
        KiotaClientFactory.get_default_middleware(None), transport
    )

    result = await pipeline.send(httpx.Request("GET", "https://example.org/private?user=42"))

    assert result is response
    assert result.content == b"original"
    spans = [
        span for span in span_exporter.get_finished_spans() if span.name == "SunsetHandler_send"
    ]
    assert len(spans) == 1
    assert dict(spans[0].attributes) == {"com.microsoft.kiota.handler.sunset.enable": True}
    event, = spans[0].events
    assert event.name == "com.microsoft.kiota.sunset_header_received"
    expected = {"sunset_date": SUNSET_DATE}
    if expected_link:
        expected["sunset_link"] = expected_link
    assert dict(event.attributes) == expected


@pytest.mark.asyncio
async def test_only_final_response_of_retried_request_reports_sunset(span_exporter, mocker):
    mocker.patch.object(RetryHandler, "get_delay_time", return_value=0)
    responses = iter(
        [
            httpx.Response(503, headers={"Sunset": "Fri, 31 Dec 2032 23:59:59 GMT"}),
            httpx.Response(200, headers={"Sunset": SUNSET_DATE}),
        ]
    )
    transport = httpx.MockTransport(lambda request: next(responses))
    pipeline = KiotaClientFactory.create_middleware_pipeline(
        KiotaClientFactory.get_default_middleware(None), transport
    )

    result = await pipeline.send(httpx.Request("GET", "https://example.org"))

    assert result.status_code == 200
    dates = [
        event.attributes["sunset_date"] for span in span_exporter.get_finished_spans()
        for event in span.events if event.name == "com.microsoft.kiota.sunset_header_received"
    ]
    assert dates == [SUNSET_DATE]


@pytest.mark.asyncio
@pytest.mark.parametrize("final_status", [200, 415])
async def test_sunset_ignores_only_discarded_compression_response(span_exporter, final_status):
    redirect_date = "Wed, 31 Dec 2031 23:59:59 GMT"
    redirect_headers = {"Location": "/new", "Sunset": redirect_date}
    responses = iter(
        [
            httpx.Response(307, headers=redirect_headers),
            httpx.Response(415, headers={"Sunset": "Fri, 31 Dec 2032 23:59:59 GMT"}),
            httpx.Response(final_status, headers={"Sunset": SUNSET_DATE}),
        ]
    )
    middleware = [CompressionHandler(), RedirectHandler(), SunsetHandler(), RetryHandler()]
    transport = httpx.MockTransport(lambda request: next(responses))
    pipeline = KiotaClientFactory.create_middleware_pipeline(middleware, transport)

    result = await pipeline.send(httpx.Request("POST", "https://example.org", content=b"body"))

    assert result.status_code == final_status
    assert result.request.url.path == "/new"
    assert "Content-Encoding" not in result.request.headers
    dates = [
        event.attributes["sunset_date"] for span in span_exporter.get_finished_spans()
        for event in span.events if event.name == "com.microsoft.kiota.sunset_header_received"
    ]
    assert dates == [redirect_date, SUNSET_DATE]


@pytest.mark.asyncio
async def test_link_without_sunset_does_not_create_event(span_exporter):
    response = httpx.Response(200, headers={"Link": '</more>; rel="sunset"'})
    request = httpx.Request("GET", "https://example.org")
    await SunsetHandler().send(request, httpx.MockTransport(lambda req: response))

    span, = span_exporter.get_finished_spans()
    assert not span.events


@pytest.mark.asyncio
@pytest.mark.parametrize("enabled", [True, False])
async def test_request_overrides_client_for_one_call(span_exporter, enabled):
    default = SunsetHandlerOption(enabled=enabled)
    middleware = KiotaClientFactory.get_default_middleware({default.get_key(): default})
    transport = httpx.MockTransport(
        lambda req: httpx.Response(200, headers={"Sunset": SUNSET_DATE})
    )
    pipeline = KiotaClientFactory.create_middleware_pipeline(middleware, transport)
    override = SunsetHandlerOption(enabled=not enabled)
    for option, expected in [(override, not enabled), (None, enabled)]:
        request = httpx.Request("GET", "https://example.org")
        if option:
            request.extensions[REQUEST_OPTIONS_KEY] = {option.get_key(): option}
        response = await pipeline.send(request)
        assert response.status_code == 200
        events = [
            event for span in span_exporter.get_finished_spans() for event in span.events
            if event.name == "com.microsoft.kiota.sunset_header_received"
        ]
        assert len(events) == int(expected)
        span_exporter.clear()


@pytest.mark.asyncio
async def test_sunset_ends_span_on_transport_error(span_exporter):

    def fail(request):
        raise httpx.ReadError("offline")

    with pytest.raises(httpx.ReadError, match="offline"):
        await SunsetHandler().send(
            httpx.Request("GET", "https://example.org"), httpx.MockTransport(fail)
        )

    span, = span_exporter.get_finished_spans()
    assert span.name == "SunsetHandler_send"
    assert not span.events
