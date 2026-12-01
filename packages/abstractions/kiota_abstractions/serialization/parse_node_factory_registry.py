from __future__ import annotations

import re
from typing import Any, Optional

from .parse_node import ParseNode
from .parse_node_factory import ParseNodeFactory


class ParseNodeFactoryRegistry(ParseNodeFactory):
    """Holds a list of all the registered factories for the various types of nodes
    """
    CONTENT_TYPE_ASSOCIATED_FACTORIES: dict[str, ParseNodeFactory] = {}

    __instance: Optional[ParseNodeFactoryRegistry] = None

    def __new__(cls, *args: Any, **kwargs: Any) -> ParseNodeFactoryRegistry:
        """Default singleton instance of the registry to be used when registering new
        factories that should be available by default.

        Returns:
            [ParseNodeFactoryRegistry]: Default singleton instance of the class
        """
        if not ParseNodeFactoryRegistry.__instance:
            ParseNodeFactoryRegistry.__instance = object.__new__(cls)
        return ParseNodeFactoryRegistry.__instance

    def get_valid_content_type(self) -> str:
        raise Exception(
            "The registry supports multiple content types. Get the registered factory instead"
        )

    def get_root_parse_node(self, content_type: str, content: bytes) -> ParseNode:
        if not content_type:
            raise Exception("Content type cannot be null")
        if content is None:
            raise Exception("Content cannot be null")

        vendor_specific_content_type = content_type.split(';')[0].strip()
        cleaned_content_type = re.sub(r'[^/]+\+', '', vendor_specific_content_type)
        # Preserve direct exact-key registrations; normal registration uses lowercase keys.
        for candidate in (
            vendor_specific_content_type, vendor_specific_content_type.lower(),
            cleaned_content_type, cleaned_content_type.lower()
        ):
            factory = self.CONTENT_TYPE_ASSOCIATED_FACTORIES.get(candidate)
            if factory:
                dispatch_type = candidate
                if not isinstance(factory, ParseNodeFactoryRegistry):
                    declared_type = factory.get_valid_content_type()
                    if declared_type.lower() == candidate.lower():
                        dispatch_type = declared_type
                return factory.get_root_parse_node(dispatch_type, content)

        raise Exception(
            f"Content type {cleaned_content_type} does not have a factory registered to be parsed"
        )
