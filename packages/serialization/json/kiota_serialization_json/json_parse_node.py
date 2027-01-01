from __future__ import annotations

import base64
import json
import re
import warnings
from collections.abc import Callable
from datetime import date, datetime, time, timedelta
from enum import Enum
from typing import Any, Optional, TypeVar, cast
from uuid import UUID

from kiota_abstractions.date_utils import (
    datetime_from_iso_format_compat,
    parse_timedelta_from_iso_format,
    time_from_iso_format_compat,
)
from kiota_abstractions.serialization import Parsable, ParsableFactory, ParseNode

T = TypeVar("T", bool, str, int, float, UUID, datetime, timedelta, date, time, bytes)

U = TypeVar("U", bound=Parsable)

K = TypeVar("K", bound=Enum)


class JsonParseNode(ParseNode):

    def __init__(self, node: Any) -> None:
        """
        Args:
            node (Any): The JsonElement\
                to initialize the node with
        """
        self._json_node = node
        self._on_before_assign_field_values: Optional[Callable[[Parsable], None]] = None
        self._on_after_assign_field_values: Optional[Callable[[Parsable], None]] = None

    def get_child_node(self, identifier: str) -> Optional[ParseNode]:
        """Gets a new parse node for the given identifier
        Args:
            identifier (str): The identifier of the current node property
        Returns:
            Optional[ParseNode]: A new parse node for the given identifier
        """
        if isinstance(node := self._json_node, dict) and identifier in node:
            return self._create_new_node(node[identifier])
        return None

    def get_str_value(self) -> Optional[str]:
        """Gets the string value from the json node
        Returns:
            str: The string value of the node
        """
        return self._get_str_value(self._json_node)

    def get_bool_value(self) -> Optional[bool]:
        """Gets the boolean value of the json node
        Returns:
            bool: The boolean value of the node
        """
        return self._get_bool_value(self._json_node)

    def get_int_value(self) -> Optional[int]:
        """Gets the integer value of the json node
        Returns:
            int: The integer value of the node
        """
        return self._get_int_value(self._json_node)

    def get_float_value(self) -> Optional[float]:
        """Gets the float value of the json node
        Returns:
            float: The number value of the node
        """
        return self._get_float_value(self._json_node)

    def get_uuid_value(self) -> Optional[UUID]:
        """Gets the UUID value of the json node
        Returns:
            UUID: The GUID value of the node
        """
        return self._get_uuid_value(self._json_node)

    def get_datetime_value(self) -> Optional[datetime]:
        """Gets the datetime value of the json node
        Returns:
            datetime: The datetime value of the node
        """
        return self._get_datetime_value(self._json_node)

    def get_timedelta_value(self) -> Optional[timedelta]:
        """Gets the timedelta value of the node
        Returns:
            timedelta: The timedelta value of the node
        """
        return self._get_timedelta_value(self._json_node)

    def get_date_value(self) -> Optional[date]:
        """Gets the date value of the node
        Returns:
            date: The datevalue of the node in terms on year, month, and day.
        """
        return self._get_date_value(self._json_node)

    def get_time_value(self) -> Optional[time]:
        """Gets the time value of the node
        Returns:
            time: The time value of the node in terms of hour, minute, and second.
        """
        return self._get_time_value(self._json_node)

    def get_collection_of_primitive_values(self, primitive_type: type[T]) -> Optional[list[T]]:
        """Gets the collection of primitive values of the node
        Args:
            primitive_type: The type of primitive to return.
        Returns:
            list[T]: The collection of primitive values
        """

        converters = {
            bool: self._get_bool_value,
            str: self._get_str_value,
            int: self._get_int_value,
            float: self._get_float_value,
            UUID: self._get_uuid_value,
            datetime: self._get_datetime_value,
            timedelta: self._get_timedelta_value,
            date: self._get_date_value,
            time: self._get_time_value,
            bytes: self._get_bytes_value,
        }

        def func(item: Any) -> Any:
            t = primitive_type if primitive_type else type(item)
            converter = converters.get(t)
            if converter is None:
                raise Exception(f"Encountered an unknown type during deserialization {t}")
            return converter(item)

        values = self._get_collection_items()
        if values is None:
            return []
        return list(map(func, values))

    def _get_collection_items(self) -> Optional[list[Any]]:
        """Resolves the underlying node into a list of raw items, or None if not a collection."""
        if self._json_node is None:
            return None
        values: Any = self._json_node
        if isinstance(values, str):
            if not values:
                return None
            try:
                values = json.loads(values)
            except json.JSONDecodeError:
                return None
        return values if isinstance(values, list) else None

    def get_collection_of_object_values(self, factory: ParsableFactory[U]) -> Optional[list[U]]:
        """Gets the collection of type U values from the json node
        Returns:
            list[U]: The collection of model object values of the node
        """
        if isinstance(self._json_node, list):
            return list(
                map(
                    lambda x: self._create_new_node(x).get_object_value(factory),
                    self._json_node,
                )
            )
        return []

    def get_collection_of_enum_values(self, enum_class: K) -> Optional[list[K]]:
        """Gets the collection of enum values of the json node
        Returns:
            list[K]: The collection of enum values
        """
        if isinstance(self._json_node, list):
            return list(
                map(
                    lambda x: self._create_new_node(x).get_enum_value(enum_class),  # type: ignore
                    self._json_node
                )
            )
        # Handle flags enums serialized as a comma-separated string by the API
        # (e.g. "deviceCodeFlow" or "deviceCodeFlow,authenticationTransfer").
        # See https://github.com/microsoft/kiota/issues/3237 for context on
        # how flags enums are represented in OpenAPI via x-ms-enum-flags.
        if isinstance(self._json_node, str) and self._json_node:
            return [
                result for value in self._json_node.split(",")
                if (result := self._create_new_node(value.strip()).get_enum_value(enum_class)
                    ) is not None
            ]
        return []

    def get_enum_value(self, enum_class: K) -> Optional[K]:
        """Gets the enum value of the node
        Returns:
            Optional[K]: The enum value of the node
        """
        if self._json_node is None:
            return None
        raw_key = str(self._json_node)
        for member in cast(type[K], enum_class):
            if member.value == raw_key:
                return member
        if not raw_key:
            return None

        camel_case_key = None
        if raw_key.lower() == "none":
            # None is a reserved keyword in python
            camel_case_key = "None_"
        else:
            camel_case_key = raw_key[0].upper() + raw_key[1:]

        try:
            return enum_class[camel_case_key]  # type: ignore
        except KeyError:
            return None

    def get_object_value(self, factory: ParsableFactory[U]) -> U:
        """Gets the model object value of the node
        Returns:
            Parsable: The model object value of the node
        """

        result = factory.create_from_discriminator_value(self)
        if on_before := self.on_before_assign_field_values:
            on_before(result)
        self._assign_field_values(result)
        if on_after := self.on_after_assign_field_values:
            on_after(result)
        return result

    def get_bytes_value(self) -> Optional[bytes]:
        """Get a bytearray value from the nodes
        Returns:
            bytearray: The bytearray value from the nodes
        """
        return self._get_bytes_value(self._json_node)

    @staticmethod
    def _get_str_value(value: Any) -> Optional[str]:
        return value if isinstance(value, str) else None

    @staticmethod
    def _get_bool_value(value: Any) -> Optional[bool]:
        return value if isinstance(value, bool) else None

    @staticmethod
    def _get_int_value(value: Any) -> Optional[int]:
        if isinstance(value, bool):
            return None
        return value if isinstance(value, int) else None

    @staticmethod
    def _get_float_value(value: Any) -> Optional[float]:
        if isinstance(value, bool):
            return None
        return float(value) if isinstance(value, (float, int)) else None

    @staticmethod
    def _get_uuid_value(value: Any) -> Optional[UUID]:
        if isinstance(value, UUID):
            return value
        if isinstance(value, str):
            return UUID(value)
        return None

    @staticmethod
    def _get_datetime_value(value: Any) -> Optional[datetime]:
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            if len(value) < 10:
                return None
            datetime_obj = datetime_from_iso_format_compat(value)
            if isinstance(datetime_obj, datetime):
                return datetime_obj
        return None

    @staticmethod
    def _get_timedelta_value(value: Any) -> Optional[timedelta]:
        if isinstance(value, timedelta):
            return value
        if isinstance(value, str):
            try:
                negative = value.startswith("-")
                duration = parse_timedelta_from_iso_format(value[1:] if negative else value)
                return -duration if negative else duration
            except (ValueError, OverflowError):
                return None
        return None

    @staticmethod
    def _get_date_value(value: Any) -> Optional[date]:
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            datetime_obj = date.fromisoformat(value)
            if isinstance(datetime_obj, date):
                return datetime_obj
        return None

    @staticmethod
    def _get_time_value(value: Any) -> Optional[time]:
        if isinstance(value, time):
            return value
        if isinstance(value, str):
            datetime_obj = time_from_iso_format_compat(value)
            if isinstance(datetime_obj, time):
                return datetime_obj
        return None

    @staticmethod
    def _get_bytes_value(value: Any) -> Optional[bytes]:
        if isinstance(value, str):
            return base64.b64decode(value)
        return None

    @property
    def on_before_assign_field_values(self) -> Optional[Callable[[Parsable], None]]:
        """Gets the callback called before the node is deserialized.
        Returns:
            Callable[[Parsable], None]: the callback called before the node is deserialized.
        """
        return self._on_before_assign_field_values

    @on_before_assign_field_values.setter
    def on_before_assign_field_values(self, value: Callable[[Parsable], None]) -> None:
        """Sets the callback called before the node is deserialized.
        Args:
            value (Callable[[Parsable], None]): the callback called before the node is
            deserialized.
        """
        self._on_before_assign_field_values = value

    @property
    def on_after_assign_field_values(self) -> Optional[Callable[[Parsable], None]]:
        """Gets the callback called before the node is deserialized.
        Returns:
            Callable[[Parsable], None]: the callback called before the node is deserialized.
        """
        return self._on_after_assign_field_values

    @on_after_assign_field_values.setter
    def on_after_assign_field_values(self, value: Callable[[Parsable], None]) -> None:
        """Sets the callback called after the node is deserialized.
        Args:
            value (Callable[[Parsable], None]): the callback called after the node is
            deserialized.
        """
        self._on_after_assign_field_values = value

    def _assign_field_values(self, item: Parsable) -> None:
        """Assigns the field values to the model object"""

        # if object is null
        if not isinstance(self._json_node, dict):
            return

        item_additional_data = None
        if not hasattr(item, "additional_data") or item.additional_data is None:
            item_additional_data = {}
        else:
            item_additional_data = item.additional_data

        field_deserializers = item.get_field_deserializers()

        for field_name, field_value in self._json_node.items():
            if field_name in field_deserializers:
                if field_value is None:
                    continue
                field_deserializer = field_deserializers[field_name]
                field_deserializer(self._create_new_node(field_value))
            elif item_additional_data is not None:
                item_additional_data[field_name] = self.try_get_anything(field_value)
            else:
                warnings.warn(
                    f"Found additional property {field_name} to \
                    deserialize but the model doesn't support additional data"
                )

    # Anchored shapes that are unambiguous date/datetime/UUID literals. Untyped
    # strings are only converted when they match one of these; anything else is
    # returned as-is. Lenient guessing (time, timedelta, compact/partial dates)
    # mangled real-world text values such as "19-2026" (parsed as a time with a
    # UTC offset), "PT" (empty duration) or "11.0" (11:00). This mirrors the
    # .NET JsonParseNode, which only attempts strict DateTime/DateTimeOffset/
    # Guid parses on strings.
    _ISO_DATETIME_OR_DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}([Tt ]\d{2}:\d{2}|$)')
    _CANONICAL_UUID_PATTERN = re.compile(
        r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$'
    )

    def try_get_anything(self, value: Any) -> Any:
        if isinstance(value, (int, float, bool)) or value is None:
            return value
        if isinstance(value, list):
            return list(map(self.try_get_anything, value))
        if isinstance(value, dict):
            return dict(map(lambda x: (x[0], self.try_get_anything(x[1])), value.items()))
        if isinstance(value, str):
            if self._ISO_DATETIME_OR_DATE_PATTERN.match(value):
                try:
                    return datetime_from_iso_format_compat(value)
                except ValueError:
                    pass
            elif self._CANONICAL_UUID_PATTERN.match(value):
                try:
                    return UUID(value)
                except ValueError:
                    pass
            return value
        raise ValueError(f"Unexpected additional value type {type(value)} during deserialization.")

    def _create_new_node(self, node: Any) -> JsonParseNode:
        new_node: JsonParseNode = JsonParseNode(node)
        if self.on_before_assign_field_values:
            new_node.on_before_assign_field_values = self.on_before_assign_field_values
        if self.on_after_assign_field_values:
            new_node.on_after_assign_field_values = self.on_after_assign_field_values
        return new_node
