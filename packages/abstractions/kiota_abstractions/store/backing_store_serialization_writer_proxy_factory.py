# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation.  All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

from ..serialization import (
    Parsable,
    SerializationWriter,
    SerializationWriterFactory,
    SerializationWriterProxyFactory,
)
from .backed_model import BackedModel


def _normalize_name(name: str) -> str:
    return "".join(char for char in name if char.isalnum()).casefold()


def _get_serialized_name(key: str, serialized_names: list[str]) -> str:
    """Gets the serialized name of a property from its key in the backing store.

    The store uses the attribute names of the model, which the generator derives from the
    serialized names: `business_phones` for `businessPhones`, `odata_type` for `@odata.type`,
    `from_` for `from`. The key is returned as is when no single serialized name matches it.

    Args:
        key (str): The key of the property in the backing store.
        serialized_names (list[str]): The serialized names of the properties of the model.

    Returns:
        str: The serialized name of the property.
    """
    if key in serialized_names:
        return key
    normalized_key = _normalize_name(key)
    matches = [name for name in serialized_names if _normalize_name(name) == normalized_key]
    return matches[0] if len(matches) == 1 else key


class BackingStoreSerializationWriterProxyFactory(SerializationWriterProxyFactory):
    """Proxy implementation of SerializationWriterFactory for the backing store that
    automatically sets the state of the backing store when serializing.
    """

    def __init__(self, concrete: SerializationWriterFactory) -> None:
        """Initializes a new instance of the BackingStoreSerializationWriterProxyFactory class
        given a concrete implementation of SerializationWriterFactory.

        Args:
            concrete (SerializationWriterFactory):  a concrete implementation of
            SerializationWriterFactory to wrap.
        """

        def on_before(x: Parsable) -> None:
            if isinstance(x, BackedModel):
                backed_model = x
                backing_store = backed_model.backing_store
                if backing_store:
                    backing_store.return_only_changed_values = True

        def on_after(x: Parsable) -> None:
            if isinstance(x, BackedModel):
                backed_model = x
                backing_store = backed_model.backing_store
                if backing_store:
                    backing_store.return_only_changed_values = False
                    backing_store.is_initialization_completed = True

        def on_start(x: Parsable, y: SerializationWriter) -> None:
            if isinstance(x, BackedModel):
                backed_model = x
                backing_store = backed_model.backing_store
                if backing_store:
                    keys = backing_store.enumerate_keys_for_values_changed_to_null()
                    if keys:
                        serialized_names = list(x.get_field_deserializers())
                        for key in keys:
                            y.write_null_value(_get_serialized_name(key, serialized_names))

        super().__init__(concrete, on_before, on_after, on_start)
