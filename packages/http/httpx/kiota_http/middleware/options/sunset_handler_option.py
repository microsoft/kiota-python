# ------------------------------------
# Copyright (c) Microsoft Corporation. All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------
from kiota_abstractions.request_option import RequestOption


class SunsetHandlerOption(RequestOption):
    """Control Sunset header telemetry for the client or an individual request."""

    SUNSET_HANDLER_OPTION_KEY = "SunsetHandlerOption"

    def __init__(self, enabled: bool = True) -> None:
        self.enabled = enabled

    @staticmethod
    def get_key() -> str:
        return SunsetHandlerOption.SUNSET_HANDLER_OPTION_KEY
