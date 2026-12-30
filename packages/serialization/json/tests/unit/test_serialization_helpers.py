import json

import pytest
from kiota_abstractions.serialization import (
    ParseNodeFactoryRegistry,
    SerializationWriterFactoryRegistry,
    deserialize,
    deserialize_collection,
    deserialize_collection_from_json,
    deserialize_from_json,
    serialize,
    serialize_collection,
    serialize_collection_to_json,
    serialize_to_json,
)

from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import (
    JsonSerializationWriterFactory,
)

from ..helpers import User2

JSON = "application/json"
USER = {"id": 1, "display_name": "Zoë", "age": 30, "gpa": 3.5}


@pytest.fixture(autouse=True)
def json_factories(monkeypatch):
    monkeypatch.setitem(
        ParseNodeFactoryRegistry().CONTENT_TYPE_ASSOCIATED_FACTORIES, JSON, JsonParseNodeFactory()
    )
    monkeypatch.setitem(
        SerializationWriterFactoryRegistry().CONTENT_TYPE_ASSOCIATED_FACTORIES, JSON,
        JsonSerializationWriterFactory()
    )


def _user(**kwargs):
    return User2(**{**USER, **kwargs})


@pytest.mark.parametrize("content_type", [JSON, "application/vnd.api+json; charset=utf-8"])
def test_serialize(content_type):
    content = serialize(content_type, _user())
    assert isinstance(content, bytes)
    assert json.loads(content) == USER
    assert serialize_to_json(_user()) == content


@pytest.mark.parametrize("container", [list, tuple, iter])
def test_serialize_collection(container):
    users = [_user(), _user(id=2)]
    content = serialize_collection(JSON, container(users))
    assert json.loads(content) == [USER, {**USER, "id": 2}]
    assert serialize_collection_to_json(container(users)) == content


def test_serialize_empty_collection():
    assert serialize_collection_to_json([]) == b"[]"


@pytest.mark.parametrize("as_bytes", [True, False])
def test_deserialize(as_bytes):
    content = json.dumps(USER, ensure_ascii=False)
    content = content.encode("utf-8") if as_bytes else content
    assert deserialize(JSON, content, User2) == _user()
    assert deserialize_from_json(content, User2) == _user()


@pytest.mark.parametrize("as_bytes", [True, False])
def test_deserialize_collection(as_bytes):
    content = json.dumps([USER, {**USER, "id": 2}], ensure_ascii=False)
    content = content.encode("utf-8") if as_bytes else content
    expected = [_user(), _user(id=2)]
    assert deserialize_collection(JSON, content, User2) == expected
    assert deserialize_collection_from_json(content, User2) == expected


def test_null_arguments():
    with pytest.raises(TypeError, match="value cannot be null"):
        serialize_to_json(None)
    with pytest.raises(TypeError, match="values cannot be null"):
        serialize_collection_to_json(None)
    with pytest.raises(Exception, match="Content cannot be null"):
        deserialize_from_json(None, User2)


def test_content_type_without_a_factory():
    with pytest.raises(Exception, match="does not have a factory registered"):
        serialize("application/unknown", _user())
    with pytest.raises(Exception, match="does not have a factory registered"):
        deserialize("application/unknown", b"{}", User2)
