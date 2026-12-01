# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation.  All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

import json
from unittest.mock import Mock

import pytest
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.serialization import (
    ParseNodeFactoryRegistry,
    SerializationWriterFactoryRegistry,
)

from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import (
    JsonSerializationWriterFactory,
)

CONTENT_TYPES = [
    "application/json",
    "application/json;charset=utf-8",
    "application/json ; charset=utf-8",
    "application/json\t; charset=utf-8",
    "application/json \t ; charset=utf-8",
    "Application/Json ; charset=utf-8",
    "application/vnd.custom+json ; version=1",
    "Application/Vnd.Custom+Json\t; version=1",
]


@pytest.fixture
def registries(monkeypatch):
    parser = ParseNodeFactoryRegistry()
    writer = SerializationWriterFactoryRegistry()
    monkeypatch.setattr(
        parser, "CONTENT_TYPE_ASSOCIATED_FACTORIES", {"application/json": JsonParseNodeFactory()}
    )
    monkeypatch.setattr(
        writer, "CONTENT_TYPE_ASSOCIATED_FACTORIES",
        {"application/json": JsonSerializationWriterFactory()}
    )
    return parser, writer


@pytest.mark.parametrize("content_type", CONTENT_TYPES)
def test_registry_parses_json_with_media_type_whitespace(registries, content_type):
    parser, _ = registries
    node = parser.get_root_parse_node(content_type, b'{"name":"sample"}')

    assert node.get_child_node("name").get_str_value() == "sample"


@pytest.mark.parametrize("content_type", CONTENT_TYPES)
def test_registry_writes_json_with_media_type_whitespace(registries, content_type):
    _, registry = registries
    writer = registry.get_serialization_writer(content_type)
    writer.write_str_value("name", "sample")

    assert json.loads(writer.get_serialized_content()) == {"name": "sample"}


@pytest.mark.parametrize("content_type", CONTENT_TYPES)
def test_request_serialization_preserves_the_content_type_header(registries, content_type):
    _, registry = registries
    adapter = Mock(spec=RequestAdapter)
    adapter.get_serialization_writer_factory.return_value = registry
    request = RequestInformation()

    request.set_content_from_scalar(adapter, content_type, "sample")

    assert json.loads(request.content) == "sample"
    assert request.headers.get("content-type") == {content_type}
