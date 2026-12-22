from typing import Callable, Optional

from kiota_abstractions.request_option import RequestOption

import httpx

from ..middleware import REQUEST_OPTIONS_KEY

# Type alias for the scrub sensitive headers callback
ScrubSensitiveHeadersCallback = Callable[[httpx.Request, httpx.URL], None]


def default_scrub_sensitive_headers(new_request: httpx.Request, original_url: httpx.URL) -> None:
    """
    The default implementation for scrubbing sensitive headers during redirects.
    Removes Authorization, Cookie, and registered authentication headers when the origin changes.
    Args:
        new_request: The new redirect request to modify
        original_url: The original request URL
    """
    if not new_request or not original_url:
        return

    new_url = new_request.url
    if not new_url:
        return

    is_different_origin = (
        original_url.host != new_url.host or original_url.scheme != new_url.scheme
        or original_url.port != new_url.port
    )

    if is_different_origin:
        new_request.headers.pop("Authorization", None)
        new_request.headers.pop("Cookie", None)
        request_options = new_request.extensions.get(REQUEST_OPTIONS_KEY, {})
        # Read optional authentication metadata without requiring a newer abstractions import.
        authentication_headers = request_options.get("com.microsoft.kiota.authentication.headers")
        for header_name in getattr(authentication_headers, "header_names", ()):
            new_request.headers.pop(header_name, None)

    # Note: Proxy-Authorization is not handled here as proxy configuration in httpx
    # is managed at the transport level and not accessible to middleware.
    # In environments where this matters, the proxy configuration should be managed
    # at the HTTP client level.


class RedirectHandlerOption(RequestOption):

    # The default number of allowed redirects
    DEFAULT_MAX_REDIRECT = 5

    # The maximum allowed redirects
    MAX_MAX_REDIRECT = 20

    REDIRECT_HANDLER_OPTION_KEY = "RedirectHandlerOption"

    def __init__(
        self,
        max_redirect: int = DEFAULT_MAX_REDIRECT,
        should_redirect: bool = True,
        allow_redirect_on_scheme_change: bool = False,
        scrub_sensitive_headers: Optional[ScrubSensitiveHeadersCallback] = None
    ) -> None:

        if max_redirect > self.MAX_MAX_REDIRECT:
            raise ValueError("MaxLimitExceeded. Maximum value for max_redirect property exceeded")

        if max_redirect < 0:
            raise ValueError(
                "MaxLimitExceeded. Negative value for max_redirect property is invalid"
            )
        self._max_redirect = max_redirect
        self._should_redirect = should_redirect
        self._allow_redirect_on_scheme_change = allow_redirect_on_scheme_change
        self._scrub_sensitive_headers = scrub_sensitive_headers or default_scrub_sensitive_headers

    @property
    def max_redirect(self) -> int:
        """The maximum number of redirects with a maximum value of 20.
        This defaults to 5 redirects."""
        return self._max_redirect

    @max_redirect.setter
    def max_redirect(self, value: int) -> None:
        if value > self.MAX_MAX_REDIRECT:
            raise ValueError("MaxLimitExceeded. Maximum value for max_redirect property exceeded")
        if value < 0:
            raise ValueError(
                "MaxLimitExceeded. Negative value for max_redirect property is invalid"
            )
        self._max_redirect = value

    @property
    def should_redirect(self) -> bool:
        return self._should_redirect

    @should_redirect.setter
    def should_redirect(self, value: bool) -> None:
        self._should_redirect = value

    @property
    def allow_redirect_on_scheme_change(self) -> bool:
        """A boolean value to determine if we redirects are allowed if the scheme changes
        (e.g. https to http). Defaults to false."""
        return self._allow_redirect_on_scheme_change

    @allow_redirect_on_scheme_change.setter
    def allow_redirect_on_scheme_change(self, value: bool) -> None:
        self._allow_redirect_on_scheme_change = value

    @property
    def scrub_sensitive_headers(self) -> ScrubSensitiveHeadersCallback:
        """The callback for scrubbing sensitive headers during redirects.
        Defaults to default_scrub_sensitive_headers."""
        return self._scrub_sensitive_headers

    @scrub_sensitive_headers.setter
    def scrub_sensitive_headers(self, value: ScrubSensitiveHeadersCallback) -> None:
        self._scrub_sensitive_headers = value

    @staticmethod
    def get_key() -> str:
        return RedirectHandlerOption.REDIRECT_HANDLER_OPTION_KEY
