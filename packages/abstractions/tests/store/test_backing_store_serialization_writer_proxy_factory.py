# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation.  All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

from unittest.mock import Mock

import pytest

from kiota_abstractions.serialization import SerializationWriter, SerializationWriterFactory
from kiota_abstractions.store import BackingStoreSerializationWriterProxyFactory
from tests.conftest import MockEntity


def written_nulls(model):
    """Runs the proxy's start callback on the model and returns the names written as null."""
    concrete = Mock(spec=SerializationWriterFactory)
    concrete.get_serialization_writer.return_value = Mock(
        spec=SerializationWriter,
        on_before_object_serialization=None,
        on_after_object_serialization=None,
        on_start_object_serialization=None,
    )
    factory = BackingStoreSerializationWriterProxyFactory(concrete)
    writer = factory.get_serialization_writer("application/json")
    writer.on_start_object_serialization(model, writer)
    return [call.args[0] for call in writer.write_null_value.call_args_list]


@pytest.mark.parametrize(
    "attribute, serialized_name", [
        ("id", "id"),
        ("business_phones", "businessPhones"),
        ("odata_type", "@odata.type"),
    ]
)
def test_null_is_written_under_the_serialized_name(mock_user, attribute, serialized_name):
    setattr(mock_user, attribute, None)

    assert written_nulls(mock_user) == [serialized_name]


@pytest.mark.parametrize(
    "attribute, serialized_names, expected", [
        ("from_", ["from", "to"], "from"),
        ("org_name", ["org-name", "name"], "org-name"),
        ("foo_bar", ["fooBar", "foo_bar"], "foo_bar"),
        ("foo_bar", ["fooBar", "foobar"], "foo_bar"),
        ("not_described", ["id"], "not_described"),
    ]
)
def test_null_name_lookup(monkeypatch, mock_user, attribute, serialized_names, expected):
    monkeypatch.setattr(
        MockEntity, "get_field_deserializers", lambda self: dict.fromkeys(serialized_names)
    )
    mock_user.backing_store.set(attribute, None)

    assert written_nulls(mock_user) == [expected]


def test_no_null_is_written_for_unset_properties(mock_user):
    mock_user.business_phones = ["+1 234 567 8901"]

    assert written_nulls(mock_user) == []
