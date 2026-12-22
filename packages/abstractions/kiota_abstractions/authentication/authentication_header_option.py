# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

from ..request_option import RequestOption


class AuthenticationHeaderOption(RequestOption):
    """Identifies authentication headers that must not cross origins during redirects."""

    def __init__(self, header_names: set[str]) -> None:
        self.header_names = {name.lower() for name in header_names}

    @staticmethod
    def get_key() -> str:
        return "com.microsoft.kiota.authentication.headers"
