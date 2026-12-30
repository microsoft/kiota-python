# ------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation.  All Rights Reserved.
# Licensed under the MIT License.
# See License in the project root for license information.
# ------------------------------------------------------------------------------

import pytest

from kiota_abstractions.store import InMemoryBackingStore
from tests.conftest import MockEntity

BUSINESS_PHONES_KEY = "business_phones"
BUSINESS_PHONES_1 = "+1 234 567 891"

def test_prevents_adding_empty_keys():
    backing_store = InMemoryBackingStore()
    with pytest.raises(ValueError):
        backing_store.set("", "Samwel")
        
def test_sets_and_gets_value_from_backing_store():
    backing_store = InMemoryBackingStore()
    assert not backing_store.enumerate_()
    backing_store.set("name", "Samwel")
    assert backing_store.enumerate_() == [("name", "Samwel")]
    assert backing_store.get("name") == "Samwel"
    
def test_prevents_duplicates_in_store():
    backing_store = InMemoryBackingStore()
    assert not backing_store.enumerate_()
    backing_store.set("name", "Samwel")
    backing_store.set("name", "Samwel 2")
    assert backing_store.enumerate_() == [("name", "Samwel 2")]
    
def test_clear_backing_store():
    backing_store = InMemoryBackingStore()
    backing_store.set("name", "Sam")
    backing_store.clear()
    backing_store.get("name") is None
    assert not backing_store.enumerate_()
    
def test_return_only_changed_values():
    backing_store = InMemoryBackingStore()
    backing_store.return_only_changed_values = True
    backing_store.is_initialization_completed = False
    backing_store.set("name", "Samwel")
    assert backing_store.get("name") is None
    assert not backing_store.enumerate_()
    
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = True
    backing_store.set("name", "Bill")
    assert backing_store.get("name") == "Bill"
    assert backing_store.enumerate_() == [("name", "Bill")]
    
def test_enumerates_values_changed_to_none_in_store():
    backing_store = InMemoryBackingStore()
    backing_store.is_initialization_completed = True
    assert not backing_store.enumerate_()
    backing_store.set("name", "Samwel")
    backing_store.set("email", "samwel@example.com")
    backing_store.set("phone", None) # remove phone
    assert backing_store.enumerate_keys_for_values_changed_to_null()
    assert backing_store.enumerate_keys_for_values_changed_to_null() == ["phone"]
    assert len(backing_store.enumerate_()) == 3
    
def test_backing_store_embedded_in_model(mock_user):
    mock_user.business_phones = [BUSINESS_PHONES_1]
    mock_user.backing_store.return_only_changed_values = True
    changed_values = dict(mock_user.backing_store.enumerate_())
    assert len(changed_values) == 1
    assert BUSINESS_PHONES_KEY in changed_values
    
def tests_backing_store_embedded_in_model_with_additonal_data_values(mock_user):
    mock_user.business_phones = [BUSINESS_PHONES_1]
    mock_user.additional_data = {"anotherExtension": None}
    mock_user.backing_store.return_only_changed_values = True
    changed_values = dict(mock_user.backing_store.enumerate_())
    assert len(changed_values) == 2
    assert BUSINESS_PHONES_KEY in changed_values
    assert "additional_data" in changed_values
    
def test_backing_store_embedded_in_model_with_collection_property_replaced_with_new_collection(mock_user):
    mock_user.business_phones = [BUSINESS_PHONES_1]
    mock_user.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == BUSINESS_PHONES_KEY
    business_phones = mock_user.backing_store.get(BUSINESS_PHONES_KEY)
    assert business_phones == [BUSINESS_PHONES_1]
    
def test_backing_store_embedded_in_model_with_collection_property_replaced_with_none(mock_user):
    mock_user.business_phones = None
    mock_user.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == BUSINESS_PHONES_KEY
    assert changed_values[0][1] == None
    values_changed_to_null = mock_user.backing_store.enumerate_keys_for_values_changed_to_null()
    assert values_changed_to_null == [BUSINESS_PHONES_KEY]
    
def test_backing_store_embedded_in_model_with_collection_property_modified_by_append(mock_user):
    mock_user.business_phones.append(BUSINESS_PHONES_1)
    mock_user.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == BUSINESS_PHONES_KEY
    assert len(mock_user.backing_store.get(BUSINESS_PHONES_KEY)) == 2 # 2 items in collection as the property was modified by add
    
def test_backing_store_embedded_in_model_by_setting_nested_backed_model(mock_user):
    mock_user.manager = MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")
    mock_user.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "manager"
    manager = changed_values[0][1]
    assert manager.id == "2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af"
    
def test_backing_store_embedded_in_model_by_updating_nested_backed_model():
    mock_user = MockEntity(
        id="84c747c1-d2c0-410d-ba50-fc23e0b4abbe",
        manager=MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")
    )
    mock_user.backing_store.is_initialization_completed = mock_user.manager.backing_store.is_initialization_completed = True
    mock_user.manager.business_phones = [BUSINESS_PHONES_1]
    mock_user.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "manager" # Backingstore should detect manager property changed
    
def test_backing_store_embedded_in_model_by_updating_nested_backed_model_returns_all_changed_nested_properties():
    mock_user = MockEntity(
        id="84c747c1-d2c0-410d-ba50-fc23e0b4abbe",
        manager=MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")
    )
    mock_user.backing_store.is_initialization_completed = mock_user.manager.backing_store.is_initialization_completed = True
    mock_user.manager.business_phones = [BUSINESS_PHONES_1]
    mock_user.backing_store.return_only_changed_values = True
    mock_user.manager.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "manager" # Backingstore should detect manager property changed
    nested_changed_values = mock_user.manager.backing_store.enumerate_()
    assert len(nested_changed_values) == 1
    assert nested_changed_values[0][0] == BUSINESS_PHONES_KEY
    
def test_backing_store_embedded_in_model_by_updating_nested_backed_model_collection_property():
    mock_user = MockEntity(
        id="84c747c1-d2c0-410d-ba50-fc23e0b4abbe",
        colleagues=[MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")]
    )
    mock_user.backing_store.is_initialization_completed = mock_user.colleagues[0].backing_store.is_initialization_completed = True
    mock_user.colleagues[0].business_phones = [BUSINESS_PHONES_1]
    mock_user.backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "colleagues" # Backingstore should detect manager property changed
    colleagues = mock_user.backing_store.get("colleagues")
    assert colleagues[0].id == "2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af"
    
def test_backing_store_embedded_in_model_by_updating_nested_backed_model_collection_property_returns_all_changed_nested_properties():
    mock_user = MockEntity(
        id="84c747c1-d2c0-410d-ba50-fc23e0b4abbe",
        colleagues=[MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")]
    )
    mock_user.backing_store.is_initialization_completed = mock_user.colleagues[0].backing_store.is_initialization_completed = True
    mock_user.colleagues[0].business_phones = [BUSINESS_PHONES_1]
    mock_user.backing_store.return_only_changed_values = True
    mock_user.colleagues[0].backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "colleagues" # Backingstore should detect manager property changed
    
def test_backing_store_embedded_in_model_by_updating_nested_backed_model_collection_property_with_extra_value_returns_changed_nested_properties():
    mock_user = MockEntity(
        id="84c747c1-d2c0-410d-ba50-fc23e0b4abbe",
        colleagues=[MockEntity(
            id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af",
            business_phones=[BUSINESS_PHONES_1]
            )]
    )
    mock_user.backing_store.is_initialization_completed = mock_user.colleagues[0].backing_store.is_initialization_completed = True
    mock_user.colleagues[0].business_phones.append("+9 876 543 219")
    mock_user.backing_store.return_only_changed_values = True
    mock_user.colleagues[0].backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "colleagues" # Backingstore should detect manager property changed
    
def test_backing_store_embedded_in_model_by_updating_nested_backed_model_collection_property_with_extra_backed_model_returns_changed_nested_properties():
    mock_user = MockEntity(
        id="84c747c1-d2c0-410d-ba50-fc23e0b4abbe",
        colleagues=[
            MockEntity(
                id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af",
                business_phones=[BUSINESS_PHONES_1])
        ]
    )
    mock_user.backing_store.is_initialization_completed = mock_user.colleagues[0].backing_store.is_initialization_completed = True
    mock_user.colleagues.append(MockEntity(id="2fe22fe5-1132-42cf-90f9-1dc17e325a74"))
    mock_user.backing_store.return_only_changed_values = True
    mock_user.colleagues[0].backing_store.return_only_changed_values = True
    changed_values = mock_user.backing_store.enumerate_()
    assert len(changed_values) == 1
    assert  changed_values[0][0] == "colleagues" # Backingstore should detect colleagues property changed
    colleagues = changed_values[0][1]
    assert len(colleagues) == 2
    assert colleagues[0].id == "2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af" # hasn't changed
    assert colleagues[1].id == "2fe22fe5-1132-42cf-90f9-1dc17e325a74"
    
        
        
    
    
    
    

        

def test_stores_tuple_values_as_they_are():
    backing_store = InMemoryBackingStore()
    backing_store.set("coordinates", (1, 2))
    assert backing_store.get("coordinates") == (1, 2)

def test_subscribers_get_previous_and_new_values():
    backing_store = InMemoryBackingStore()
    changes = []
    backing_store.subscribe(lambda key, old, new: changes.append((key, old, new)))
    backing_store.set("name", "Samwel")
    backing_store.set("name", "Bill")
    assert changes == [("name", None, "Samwel"), ("name", "Samwel", "Bill")]


@pytest.mark.parametrize("removed", [("second",), ("second", "third")])
def test_notification_skips_subscriptions_removed_by_an_earlier_callback(removed):
    backing_store = InMemoryBackingStore()
    changes = []

    def first(key, old, new):
        changes.append(("first", key, old, new))
        if new == "initial":
            for subscription_id in removed:
                backing_store.unsubscribe(subscription_id)

    backing_store.subscribe(first, "first")
    backing_store.subscribe(lambda *args: changes.append(("second", *args)), "second")
    backing_store.subscribe(lambda *args: changes.append(("third", *args)), "third")
    backing_store.set("name", "initial")
    backing_store.set("name", "updated")
    remaining = [name for name in ["first", "second", "third"] if name not in removed]
    assert changes == [
        (name, "name", old, new)
        for old, new in [(None, "initial"), ("initial", "updated")]
        for name in remaining
    ]
    assert backing_store.get("name") == "updated"


def test_notification_allows_a_callback_to_unsubscribe_itself():
    backing_store = InMemoryBackingStore()
    changes = []

    def once(*args):
        changes.append("once")
        backing_store.unsubscribe("once")

    backing_store.subscribe(once, "once")
    backing_store.subscribe(lambda *args: changes.append("persistent"), "persistent")
    backing_store.set("name", "initial")
    backing_store.set("name", "updated")
    assert changes == ["once", "persistent", "persistent"]


def test_notification_defers_new_subscriptions_to_the_next_change():
    backing_store = InMemoryBackingStore()
    changes = []

    def first(key, old, new):
        changes.append("first")
        if new == "initial":
            backing_store.subscribe(lambda *args: changes.append("new"), "new")

    backing_store.subscribe(first, "first")
    backing_store.set("name", "initial")
    assert changes == ["first"]
    backing_store.set("name", "updated")
    assert changes == ["first", "first", "new"]


def test_notification_uses_a_replacement_for_a_pending_subscription():
    backing_store = InMemoryBackingStore()
    changes = []
    backing_store.subscribe(
        lambda *args: backing_store.subscribe(lambda *args: changes.append("new"), "pending"),
        "first",
    )
    backing_store.subscribe(lambda *args: changes.append("old"), "pending")
    backing_store.set("name", "value")
    assert changes == ["new"]


def test_notification_calls_falsy_callable_subscribers():
    backing_store = InMemoryBackingStore()
    changes = []

    class FalsyCallback:
        def __bool__(self):
            return False

        def __call__(self, *args):
            changes.append(args)

    backing_store.subscribe(FalsyCallback())
    backing_store.set("name", "value")
    assert changes == [("name", None, "value")]


def test_notification_propagates_callback_key_errors():
    backing_store = InMemoryBackingStore()
    error = KeyError("raised by the callback")

    def failing(*args):
        raise error

    backing_store.subscribe(failing)
    with pytest.raises(KeyError) as raised:
        backing_store.set("name", "value")
    assert raised.value is error

def test_list_items_notify_the_store_once_per_change():
    backing_store = InMemoryBackingStore()
    colleague = MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")
    backing_store.set("colleagues", [colleague])
    backing_store.set("colleagues", [colleague])
    changes = []
    backing_store.subscribe(lambda key, old, new: changes.append(key))
    for new_id in ("first", "second", "third"):
        colleague.id = new_id
    assert changes == ["colleagues"] * 3

def test_list_item_shared_by_two_stores_notifies_both():
    first, second = InMemoryBackingStore(), InMemoryBackingStore()
    colleague = MockEntity(id="2f8c9b8c-8ea0-46b2-9c6d-660c9b7bf6af")
    first.set("colleagues", [colleague])
    second.set("colleagues", [colleague])
    changes = []
    first.subscribe(lambda key, old, new: changes.append("first"))
    second.subscribe(lambda key, old, new: changes.append("second"))
    colleague.id = "2fe22fe5-1132-42cf-90f9-1dc17e325a74"
    assert changes == ["first", "second"]

def test_completing_initialization_clears_a_resized_list():
    backing_store = InMemoryBackingStore()
    numbers = [1]
    backing_store.set("numbers", numbers)
    numbers.append(2)
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = True
    assert not backing_store.enumerate_()


def test_replaced_model_is_tracked_and_old_model_is_detached():
    backing_store = InMemoryBackingStore()
    old = MockEntity(id="old")
    current = MockEntity(id="current")
    backing_store.set("manager", old)
    backing_store.set("manager", current)
    backing_store.is_initialization_completed = True

    backing_store.return_only_changed_values = True
    current.id = "current edited"
    assert backing_store.get("manager") is current

    backing_store.return_only_changed_values = False
    old.id = "detached edited"
    assert backing_store.get("manager") is current


def test_clear_detaches_nested_models():
    backing_store = InMemoryBackingStore()
    manager = MockEntity(id="manager")
    colleague = MockEntity(id="colleague")
    backing_store.set("manager", manager)
    backing_store.set("colleagues", [colleague])
    backing_store.clear()

    manager.id = "edited after clear"
    colleague.id = "edited after clear"
    assert backing_store.enumerate_() == []


def test_items_of_a_replaced_list_are_detached():
    backing_store = InMemoryBackingStore()
    old_item = MockEntity(id="old")
    new_item = MockEntity(id="new")
    old_list = [old_item]
    new_list = [new_item]
    backing_store.set("colleagues", old_list)
    backing_store.set("colleagues", new_list)
    backing_store.is_initialization_completed = True

    old_item.id = "detached edited"
    assert backing_store.get("colleagues") is new_list
    backing_store.return_only_changed_values = True
    assert backing_store.get("colleagues") is None

    new_item.id = "edited"
    assert backing_store.get("colleagues") is new_list


def test_model_moved_from_a_list_to_the_key_stays_the_stored_value():
    backing_store = InMemoryBackingStore()
    child = MockEntity(id="child")
    backing_store.set("manager", [child])
    backing_store.set("manager", child)
    backing_store.is_initialization_completed = True

    child.id = "edited"
    assert backing_store.get("manager") is child


def test_large_list_items_stay_attached_after_a_nested_edit():
    backing_store = InMemoryBackingStore()
    items = [MockEntity(id=str(i)) for i in range(50)]
    backing_store.set("colleagues", items)
    backing_store.is_initialization_completed = True
    backing_store.return_only_changed_values = True

    items[0].id = "edited"
    assert backing_store.get("colleagues") is items
    backing_store.is_initialization_completed = True
    items[-1].id = "edited"
    assert backing_store.get("colleagues") is items
