import asyncio
import datetime
import random
import re
from dataclasses import dataclass
from email.utils import parsedate_to_datetime
from typing import Optional

from kiota_abstractions.request_option import RequestOption
from opentelemetry.semconv.attributes.http_attributes import HTTP_RESPONSE_STATUS_CODE

import httpx

from .middleware import REQUEST_OPTIONS_KEY, BaseMiddleware, SendRequest, _wrap_claims_replay
from .options import RetryHandlerOption

RETRY_ATTEMPT = "Retry-Attempt"
_RETRY_CHECKPOINT_ATTR = "_kiota_retry_checkpoint"


@dataclass(frozen=True)
class _RetryCheckpoint:
    counts: dict[int, int]
    resume: bool


def _track_hop_retries(request: httpx.Request) -> None:
    setattr(request, _RETRY_CHECKPOINT_ATTR, _RetryCheckpoint({}, resume=False))


def _resume_hop_retries(request: httpx.Request, replay: httpx.Request) -> None:
    checkpoint: Optional[_RetryCheckpoint] = getattr(request, _RETRY_CHECKPOINT_ATTR, None)
    if checkpoint is not None and checkpoint.counts:
        setattr(replay, _RETRY_CHECKPOINT_ATTR, _RetryCheckpoint(checkpoint.counts, resume=True))


class RetryHandler(BaseMiddleware):
    """Retries a request on 429, 503 and 504 (``DEFAULT_RETRY_STATUS_CODES``) for the
    methods in ``DEFAULT_ALLOWED_METHODS``, using the ``RetryHandlerOption`` of the
    request or the one given to the constructor: ``max_retry`` (retries after the first
    attempt), ``max_delay`` (a base delay, see ``get_delay_time``) and ``should_retry``.
    Each invocation counts its own retries; ``Retry-Attempt`` is an outbound header.

    The delay before a retry comes from ``get_delay_time``: a ``Retry-After`` response
    header above zero is used as parsed, without a cap; otherwise
    ``backoff_factor * 2 ** (retry_count - 1)``, plus up to one second of jitter, plus
    the option's ``max_delay``, capped at ``backoff_max`` (``MAXIMUM_BACKOFF``, 120
    seconds, by default). No retry happens when the delay is
    ``RetryHandlerOption.MAX_DELAY`` (180 seconds) or more.
    """
    DEFAULT_BACKOFF_FACTOR: float = 0.5

    MAXIMUM_BACKOFF: int = 120

    # A list of status codes that needs to be retried
    # 429 - Too many requests
    # 503 - Service unavailable
    # 504 - Gateway timeout
    DEFAULT_RETRY_STATUS_CODES: set[int] = {429, 503, 504}

    DEFAULT_ALLOWED_METHODS: frozenset[str] = frozenset(
        ['HEAD', 'GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS', 'QUERY']
    )

    # Methods that aren't idempotent, so a retry can repeat their side effect
    NON_IDEMPOTENT_METHODS: frozenset[str] = frozenset(['POST', 'PATCH'])

    # By common service convention, these status codes mean the server didn't process
    # the request, so resending it is treated as safe for any method
    # 429 - Too many requests
    # 503 - Service unavailable
    UNPROCESSED_STATUS_CODES: frozenset[int] = frozenset({429, 503})

    def __init__(self, options: Optional[RetryHandlerOption] = None) -> None:
        super().__init__()
        self.allowed_methods: frozenset[str] = self.DEFAULT_ALLOWED_METHODS
        self.backoff_factor: float = self.DEFAULT_BACKOFF_FACTOR
        self.backoff_max: int = self.MAXIMUM_BACKOFF
        self.options = RetryHandlerOption() if options is None else options
        self.respect_retry_after_header: bool = self.options.DEFAULT_SHOULD_RETRY
        self.retry_on_status_codes: set[int] = self.DEFAULT_RETRY_STATUS_CODES

    async def send(
        self, request: httpx.Request, transport: httpx.AsyncBaseTransport
    ) -> httpx.Response:
        """
        Sends the http request object to the next middleware or retries the request if necessary.
        """
        current_options = self._get_current_options(request)
        request_options = request.extensions.get(REQUEST_OPTIONS_KEY)
        send_next = super().send

        async def send(current: httpx.Request) -> httpx.Response:
            return await send_next(current, transport)

        async def replay(current: httpx.Request, sender: SendRequest) -> httpx.Response:
            if request_options is not None:
                current.extensions[REQUEST_OPTIONS_KEY] = request_options
            return await self._send_with_retry(current, sender, current_options)

        response = await self._send_with_retry(request, send, current_options)
        _wrap_claims_replay(response, replay)
        return response

    async def _send_with_retry(
        self, request: httpx.Request, send: SendRequest, current_options: RetryHandlerOption
    ) -> httpx.Response:
        response = None
        _span = self._create_observability_span(request, "RetryHandler_send")
        request_options = request.extensions.get(REQUEST_OPTIONS_KEY)
        _span.set_attribute("com.microsoft.kiota.handler.retry.enable", True)
        _span.end()
        retry_valid = current_options.should_retry
        checkpoint: Optional[_RetryCheckpoint] = getattr(request, _RETRY_CHECKPOINT_ATTR, None)
        # A verified compression replay can resume this handler's budget once.
        retry_count = checkpoint.counts.pop(id(self), 0) if checkpoint and checkpoint.resume else 0

        while retry_valid:
            response = await send(request)
            _retry_span = self._create_observability_span(
                request, f"RetryHandler_send - attempt {retry_count}"
            )
            retry_valid = self.check_retry_valid(retry_count, current_options)

            # Get the delay time between retries
            delay = self.get_delay_time(retry_count, response, current_options.max_delay)

            # Check if the request needs to be retried based on the response method
            # and status code
            should_retry = self.should_retry(request, current_options, response)
            if all([should_retry, retry_valid, delay < RetryHandlerOption.MAX_DELAY]):
                # release the discarded response's connection before retrying
                await response.aclose()
                await asyncio.sleep(delay)
                # increment the count for retries
                retry_count += 1
                request.headers.update({RETRY_ATTEMPT: f'{retry_count}'})
                # The last middleware strips options before sending to the transport.
                if request_options is not None:
                    request.extensions[REQUEST_OPTIONS_KEY] = request_options
                _retry_span.set_attribute(HTTP_RESPONSE_STATUS_CODE, response.status_code)
                _retry_span.set_attribute('http.request.resend_count', retry_count)
                _retry_span.end()
                continue
            _retry_span.end()
            break
        if response is None:
            response = await send(request)
        if checkpoint is not None and not checkpoint.resume:
            checkpoint.counts[id(self)] = retry_count
        return response

    def _get_current_options(self, request: httpx.Request) -> RetryHandlerOption:
        """Returns the options to use for the request.Overries default options if
        request options are passed.

        Args:
            request (httpx.Request): The prepared request object

        Returns:
            RetryHandlerOption: The options to used.
        """
        request_options = request.extensions.get(REQUEST_OPTIONS_KEY)
        if request_options:
            current_options: RetryHandlerOption = request_options.get(
                RetryHandlerOption.get_key(), self.options
            )
            return current_options
        return self.options

    def should_retry(
        self, request: httpx.Request, options: RetryHandlerOption, response: httpx.Response
    ) -> bool:
        """
        Determines whether the request should be retried
        Checks if the request method is in allowed methods
        Checks if the response status code is in retryable status codes.
        """
        if not self._is_method_retryable(request):
            return False
        if not self._is_request_payload_buffered(request):
            return False
        if not self._is_retryable_for_method(request, options, response):
            return False
        return options.max_retry > 0 and response.status_code in self.retry_on_status_codes

    def _is_retryable_for_method(
        self, request: httpx.Request, options: RetryHandlerOption, response: httpx.Response
    ) -> bool:
        """
        Checks whether the response allows resending the request, given its method.
        With retry_unprocessed_mutations_only set, POST and PATCH requests are retried
        only after a response showing the server didn't process them, because any other
        response may arrive after the server already acted on the request.
        """
        if not options.retry_unprocessed_mutations_only:
            return True
        if request.method.upper() not in self.NON_IDEMPOTENT_METHODS:
            return True
        return response.status_code in self.UNPROCESSED_STATUS_CODES

    def _is_method_retryable(self, request: httpx.Request) -> bool:
        """
        Checks if a given request should be retried upon, depending on
        whether the HTTP method is in the set of allowed methods
        """
        if request.method.upper() not in self.allowed_methods:
            return False
        return True

    def _is_request_payload_buffered(self, request: httpx.Request) -> bool:
        """
        Checks if the request payload is buffered/rewindable.
        Payloads with forward only streams will return false and have the responses
        returned without any retry attempt.
        """
        if request.method.upper() in frozenset(['HEAD', 'GET', 'DELETE', 'OPTIONS']):
            return True
        if request.headers.get('Content-Type') == "application/octet-stream":
            return False
        return True

    def check_retry_valid(self, retry_count: int, options: RetryHandlerOption) -> bool:
        """
        Check that the max retries limit has not been hit
        """
        if retry_count < options.max_retry:
            return True
        return False

    def get_delay_time(
        self,
        retry_count: int,
        response: Optional[httpx.Response] = None,
        delay: float = RetryHandlerOption.DEFAULT_DELAY
    ) -> float:
        """Get the time in seconds to delay before the next attempt.

        A ``Retry-After`` response header that parses to more than zero seconds is
        returned without a cap; zero or a missing header falls through to the backoff.
        The backoff is ``backoff_factor * 2 ** (retry_count - 1)``, plus up to one second
        of jitter, plus ``delay`` (the option's ``max_delay``, a base delay added to every
        attempt), capped at ``backoff_max``.
        """
        retry_after = self._get_retry_after(response)
        if retry_after:
            return retry_after
        return self._get_delay_time_exp_backoff(retry_count, delay)

    def _get_delay_time_exp_backoff(self, retry_count: int, delay: float) -> float:
        """
        Get time in seconds to delay between retry attempts based on an exponential
        backoff value.
        """
        exp_backoff_value: float = self.backoff_factor * +(2**(retry_count - 1))
        backoff_value = exp_backoff_value + (random.randint(0, 1000) / 1000) + delay

        backoff = min(self.backoff_max, backoff_value)
        return backoff

    def _get_retry_after(self, response: Optional[httpx.Response]) -> Optional[float]:
        """
        Check if retry-after is specified in the response header and get the value
        """
        if response is None:
            return None
        retry_after = response.headers.get("retry-after")
        if retry_after:
            return self._parse_retry_after(retry_after)
        return None

    def _parse_retry_after(self, retry_after: str) -> Optional[float]:
        """
        Helper to parse Retry-After and get value in seconds. Returns None when the
        value is neither a number of seconds nor an HTTP date.
        """
        if re.match(r"\d+,\d+$", retry_after):
            retry_after = retry_after.split(",")[0]
        try:
            return max(0, int(retry_after))
        except ValueError:
            pass
        try:
            retry_date = parsedate_to_datetime(retry_after)
        except ValueError:
            return None
        if retry_date.tzinfo is None:
            retry_date = retry_date.replace(tzinfo=datetime.timezone.utc)
        return max(0.0, (retry_date - datetime.datetime.now(retry_date.tzinfo)).total_seconds())
