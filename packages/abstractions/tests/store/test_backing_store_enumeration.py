# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation.  All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

import pytest

from kiota_abstractions.store import InMemoryBackingStore
from tests.conftest import MockEntity


@pytest.mark.parametrize("changed_only", [False, True])
@pytest.mark.parametrize("value", [[], [1, 2], [["nested"]]])
def test_enumeration_returns_the_stored_list(changed_only, value):
    backing_store = InMemoryBackingStore()
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = changed_only
    backing_store.set("items", value)

    assert backing_store.enumerate_() == [("items", value)]
    assert dict(backing_store.enumerate_())["items"] is value
    assert backing_store.get("items") is value


@pytest.mark.parametrize("changed_only", [False, True])
@pytest.mark.parametrize("value", [False, 0, None, (1, 2)])
def test_enumeration_preserves_non_list_values(changed_only, value):
    backing_store = InMemoryBackingStore()
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = changed_only
    backing_store.set("value", value)

    assert backing_store.enumerate_() == [("value", value)]
    assert dict(backing_store.enumerate_())["value"] is value


@pytest.mark.parametrize("changed_only", [False, True])
def test_enumeration_filters_unchanged_lists(changed_only):
    backing_store = InMemoryBackingStore()
    items = [1]
    backing_store.set("items", items)
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = changed_only

    assert backing_store.enumerate_() == ([] if changed_only else [("items", items)])


@pytest.mark.parametrize("changed_only", [False, True])
def test_enumeration_returns_resized_lists(changed_only):
    backing_store = InMemoryBackingStore()
    items = [1]
    backing_store.set("items", items)
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = changed_only
    items.append(2)

    assert backing_store.enumerate_() == [("items", [1, 2])]
    assert dict(backing_store.enumerate_())["items"] is items


@pytest.mark.parametrize("changed_only", [False, True])
def test_enumeration_returns_the_stored_model_list(changed_only):
    backing_store = InMemoryBackingStore()
    colleague = MockEntity(id="before")
    colleagues = [colleague]
    backing_store.set("colleagues", colleagues)
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = changed_only
    colleague.id = "after"

    result = dict(backing_store.enumerate_())["colleagues"]
    assert result is colleagues
    assert result[0] is colleague
    assert result[0].id == "after"
