"""Shorthand functions to serialize and deserialize models without a request adapter.

They use the factories registered in SerializationWriterFactoryRegistry and
ParseNodeFactoryRegistry. Creating a generated client registers its default factories.
"""
from __future__ import annotations

from collections.abc import Iterable
from typing import TypeVar, Union

from .parsable import Parsable
from .parsable_factory import ParsableFactory
from .parse_node import ParseNode
from .parse_node_factory_registry import ParseNodeFactoryRegistry
from .serialization_writer_factory_registry import SerializationWriterFactoryRegistry

U = TypeVar("U", bound=Parsable)

JSON_CONTENT_TYPE = "application/json"


def serialize(content_type: str, value: Parsable) -> bytes:
    """Serializes a model object.

    If the backing store is enabled for the registered factory, the model is written the same
    way as in a request: it can leave out unchanged values, and afterwards all its values are
    marked as unchanged.
    A MultipartBody with model parts needs its request_adapter set before it is serialized.

    Args:
        content_type (str): The content type to serialize to.
        value (Parsable): The model object to serialize.

    Returns:
        bytes: The serialized content.
    """
    if value is None:
        raise TypeError("value cannot be null.")
    writer = SerializationWriterFactoryRegistry().get_serialization_writer(content_type)
    writer.write_object_value(None, value)
    return writer.get_serialized_content()


def serialize_collection(content_type: str, values: Iterable[Parsable]) -> bytes:
    """Serializes a collection of model objects.

    If the backing store is enabled for the registered factory, the models are written the same
    way as in a request: they can leave out unchanged values, and afterwards all their values
    are marked as unchanged.

    Args:
        content_type (str): The content type to serialize to.
        values (Iterable[Parsable]): The model objects to serialize.

    Returns:
        bytes: The serialized content.
    """
    if values is None:
        raise TypeError("values cannot be null.")
    writer = SerializationWriterFactoryRegistry().get_serialization_writer(content_type)
    writer.write_collection_of_object_values(None, list(values))
    return writer.get_serialized_content()


def deserialize(content_type: str, content: Union[bytes, str], factory: ParsableFactory[U]) -> U:
    """Deserializes content into a model object.

    Args:
        content_type (str): The content type of the content.
        content (Union[bytes, str]): The content to deserialize.
        factory (ParsableFactory[U]): The factory to create the model object with, usually
        the model class.

    Returns:
        U: The model object.
    """
    return _get_root_parse_node(content_type, content).get_object_value(factory)


def deserialize_collection(
    content_type: str, content: Union[bytes, str], factory: ParsableFactory[U]
) -> list[U]:
    """Deserializes content into a list of model objects.

    Args:
        content_type (str): The content type of the content.
        content (Union[bytes, str]): The content to deserialize.
        factory (ParsableFactory[U]): The factory to create the model objects with, usually
        the model class.

    Returns:
        list[U]: The model objects.
    """
    root_node = _get_root_parse_node(content_type, content)
    return root_node.get_collection_of_object_values(factory) or []


def serialize_to_json(value: Parsable) -> bytes:
    """Serializes a model object to JSON. See serialize.

    Args:
        value (Parsable): The model object to serialize.

    Returns:
        bytes: The serialized JSON.
    """
    return serialize(JSON_CONTENT_TYPE, value)


def serialize_collection_to_json(values: Iterable[Parsable]) -> bytes:
    """Serializes a collection of model objects to JSON. See serialize_collection.

    Args:
        values (Iterable[Parsable]): The model objects to serialize.

    Returns:
        bytes: The serialized JSON.
    """
    return serialize_collection(JSON_CONTENT_TYPE, values)


def deserialize_from_json(content: Union[bytes, str], factory: ParsableFactory[U]) -> U:
    """Deserializes JSON into a model object.

    Args:
        content (Union[bytes, str]): The JSON to deserialize.
        factory (ParsableFactory[U]): The factory to create the model object with, usually
        the model class.

    Returns:
        U: The model object.
    """
    return deserialize(JSON_CONTENT_TYPE, content, factory)


def deserialize_collection_from_json(content: Union[bytes, str],
                                     factory: ParsableFactory[U]) -> list[U]:
    """Deserializes a JSON array into a list of model objects.

    Args:
        content (Union[bytes, str]): The JSON to deserialize.
        factory (ParsableFactory[U]): The factory to create the model objects with, usually
        the model class.

    Returns:
        list[U]: The model objects.
    """
    return deserialize_collection(JSON_CONTENT_TYPE, content, factory)


def _get_root_parse_node(content_type: str, content: Union[bytes, str]) -> ParseNode:
    if isinstance(content, str):
        content = content.encode("utf-8")
    return ParseNodeFactoryRegistry().get_root_parse_node(content_type, content)
