import json
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace
from uuid import UUID

import pytest

from kiota_serialization_json.json_serialization_writer import JsonSerializationWriter
from kiota_serialization_json.json_parse_node import JsonParseNode

from ..helpers import OfficeLocation, Team, User, User2


class FalseBoolUser(User):
    def __bool__(self):
        return False


class ZeroLengthUser(User):
    def __len__(self):
        return 0


@pytest.mark.parametrize("model_type", [FalseBoolUser, ZeroLengthUser])
@pytest.mark.parametrize("location", ["root", "nested", "collection", "merge"])
def test_write_falsy_object_value(model_type, location):
    model = model_type(mobile_phone="+1 234 567 891")
    writer = JsonSerializationWriter()
    callbacks = []
    writer.on_before_object_serialization = lambda value: callbacks.append(("before", value))
    writer.on_start_object_serialization = lambda value, target: callbacks.append(("start", value))
    writer.on_after_object_serialization = lambda value: callbacks.append(("after", value))
    expected = {"mobile_phone": "+1 234 567 891"}

    if location == "root":
        writer.write_object_value(None, model)
    elif location == "nested":
        writer.write_object_value("profile", model)
        expected = {"profile": expected}
    elif location == "collection":
        writer.write_collection_of_object_values("profiles", [model])
        expected = {"profiles": [expected]}
    else:
        writer.write_object_value(None, model, User(is_active=True))
        expected["is_active"] = True

    assert json.loads(writer.get_serialized_content()) == expected
    assert [event for event, value in callbacks if value is model] == ["before", "start", "after"]


@pytest.mark.parametrize("model_type", [FalseBoolUser, ZeroLengthUser])
def test_write_falsy_additional_object_value(model_type):
    writer = JsonSerializationWriter()
    writer.write_object_value(None, None, model_type(mobile_phone="+1 234 567 891"))
    assert json.loads(writer.get_serialized_content()) == {"mobile_phone": "+1 234 567 891"}


@pytest.mark.parametrize("key", [None, "profile"])
def test_write_none_object_does_not_serialize_or_invoke_callbacks(key):
    writer = JsonSerializationWriter()
    callbacks = []
    writer.on_before_object_serialization = lambda value: callbacks.append("before")
    writer.on_start_object_serialization = lambda value, target: callbacks.append("start")
    writer.on_after_object_serialization = lambda value: callbacks.append("after")
    writer.write_object_value(key, None)

    assert json.loads(writer.get_serialized_content()) == {}
    assert callbacks == []


@pytest.fixture
def user_1():
    user = User()
    user.updated_at = datetime(2022,1,27,12,59,45,596117).fromisoformat("2022-01-27T12:59:45.596117+00:00")
    user.is_active = True
    user.id = UUID("8f841f30-e6e3-439a-a812-ebd369559c36")
    return user


@pytest.fixture
def user_2():
    user = User2()
    user.age = 32
    user.display_name = "John Doe"
    return user


def test_write_str_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_str_value("displayName", "Adele Vance")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"displayName": "Adele Vance"}'


def test_write_string_value_no_key():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_str_value(None, "Adele Vance")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '"Adele Vance"'


def test_write_bool_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_bool_value("isActive", True)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"isActive": true}'


def test_write_int_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_int_value("timestamp", 28192199291929192)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"timestamp": 28192199291929192}'


def test_write_float_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_float_value("gpa", 3.2)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"gpa": 3.2}'


def test_write_float_value_with_int():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_float_value("float", 3)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode("utf-8")
    assert content_string == '{"float": 3.0}'


def test_write_uuid_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_uuid_value("id", UUID("8f841f30-e6e3-439a-a812-ebd369559c36"))
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"id": "8f841f30-e6e3-439a-a812-ebd369559c36"}'


def test_write_uuid_value_with_valid_string():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_uuid_value("id", "8f841f30-e6e3-439a-a812-ebd369559c36")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"id": "8f841f30-e6e3-439a-a812-ebd369559c36"}'


def test_write_uuid_value_with_invalid_string():
    with pytest.raises(ValueError) as excinfo:
        json_serialization_writer = JsonSerializationWriter()
        json_serialization_writer.write_uuid_value("id", "invalid-uuid-string")
    assert "Invalid UUID string value found for property id" in str(excinfo.value)


def test_write_datetime_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_datetime_value(
        "updatedAt", datetime.fromisoformat('2022-01-27T12:59:45.596117+00:00')
    )
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"updatedAt": "2022-01-27T12:59:45.596117+00:00"}'


def test_write_datetime_value_valid_string():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_datetime_value("updatedAt", "2022-01-27T12:59:45.596117")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"updatedAt": "2022-01-27T12:59:45.596117+00:00"}'


def test_write_datetime_value_valid_string():
    with pytest.raises(ValueError) as excinfo:
        json_serialization_writer = JsonSerializationWriter()
        json_serialization_writer.write_datetime_value("updatedAt", "invalid-datetime-string")
    assert "Invalid datetime string value found for property updatedAt" in str(excinfo.value)


def test_write_timedelta_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_timedelta_value(
        "diff", (
            datetime.fromisoformat('2022-01-27T12:59:45.596117') -
            datetime.fromisoformat('2022-01-27T10:59:45.596117')
        )
    )
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"diff": "P0DT7200.000000S"}'


@pytest.mark.parametrize("value, expected", [
    (timedelta(days=2, microseconds=1), "P2DT0.000001S"),
    (timedelta(microseconds=-1), "-P0DT0.000001S"),
    (timedelta.max, "P999999999DT86399.999999S"),
    (timedelta.min, "-P999999999DT0.000000S"),
    (timedelta(0), "P0DT0.000000S"),
])
def test_iso_timedelta_wire_roundtrip(value, expected):
    writer = JsonSerializationWriter()
    writer.write_timedelta_value(None, value)
    content = writer.get_serialized_content()
    assert expected.encode() in content
    node = JsonParseNode(json.loads(content))
    assert node.get_timedelta_value() == value


def test_write_timedelta_value_valid_string():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_timedelta_value("diff", "PT2H")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"diff": "PT2H"}'


def test_write_timedelta_value_invalid_string():
    with pytest.raises(ValueError) as excinfo:
        json_serialization_writer = JsonSerializationWriter()
        json_serialization_writer.write_timedelta_value("diff", "invalid-timedelta-string")
    assert "Invalid timedelta string value found for property diff" in str(excinfo.value)


@pytest.mark.parametrize("value", ["50001140846:00021", "P1000000000D"])
def test_write_timedelta_value_out_of_range_string(value):
    json_serialization_writer = JsonSerializationWriter()
    with pytest.raises(ValueError, match="Invalid timedelta string value found for property diff"):
        json_serialization_writer.write_timedelta_value("diff", value)


def test_write_date_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_date_value("birthday", date(2000,9,4))
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"birthday": "2000-09-04"}'


def test_write_date_value_valid_string():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_date_value("birthday", "2000-09-04")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"birthday": "2000-09-04"}'


def test_write_date_value_invalid_string():
    with pytest.raises(ValueError) as excinfo:
        json_serialization_writer = JsonSerializationWriter()
        json_serialization_writer.write_date_value("birthday", "invalid-date-string")
    assert "Invalid date string value found for property birthday" in str(excinfo.value)


def test_write_time_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_time_value(
        "time",
        datetime.fromisoformat('2022-01-27T12:59:45.596117').time()
    )
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"time": "12:59:45.596117"}'


def test_write_time_value_valid_string():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_time_value("time", "12:59:45.596117")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"time": "12:59:45.596117"}'


def test_write_time_value_invalid_string():
    with pytest.raises(ValueError) as excinfo:
        json_serialization_writer = JsonSerializationWriter()
        json_serialization_writer.write_time_value("time", "invalid-time-string")
    assert "Invalid time string value found for property time" in str(excinfo.value)


def test_write_collection_of_primitive_values():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_collection_of_primitive_values(
        "businessPhones", ["+1 412 555 0109", 1]
    )
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"businessPhones": ["+1 412 555 0109", 1]}'


@pytest.mark.parametrize("key", [None, "matrix"])
@pytest.mark.parametrize("value", [
    [[1, 2, 3]],
    [[], [[1], [2, 3]]],
    [[1, None], [False], [{"nested": [[], [3]]}]],
])
def test_write_any_value_nested_lists(key, value):
    writer = JsonSerializationWriter()
    writer.write_any_value(key, value)
    expected = {key: value} if key else value
    assert json.loads(writer.get_serialized_content()) == expected


def test_write_additional_data_nested_lists():
    writer = JsonSerializationWriter()
    value = {"matrix": [[1, 2], [3, 4]]}
    writer.write_additional_data_value(value)
    assert json.loads(writer.get_serialized_content()) == value


def test_write_any_value_nested_lists_serializes_models(user_2):
    writer = JsonSerializationWriter()
    writer.write_any_value(None, [[user_2], [date(2022, 1, 27)]])
    assert json.loads(writer.get_serialized_content()) == [
        [{"display_name": "John Doe", "age": 32}], ["2022-01-27"]
    ]


def test_write_any_value_nested_lists_rejects_unsupported_values():
    writer = JsonSerializationWriter()
    with pytest.raises(TypeError):
        writer.write_any_value(None, [[object()]])


@pytest.mark.parametrize("value", [[1, [2]], [{"value": 1}, [2]], [[1], None]])
def test_write_any_value_rejects_mixed_collection_types(value):
    writer = JsonSerializationWriter()
    with pytest.raises(TypeError, match="Encountered an unknown collection type"):
        writer.write_any_value(None, value)


def test_write_collection_of_object_values(user_1, user_2):
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_collection_of_object_values("users", [user_1, user_2])
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"users": [{"id": "8f841f30-e6e3-439a-a812-ebd369559c36", '\
        '"updated_at": "2022-01-27T12:59:45.596117+00:00", "is_active": true}, '\
        '{"display_name": "John Doe", "age": 32}]}'


def test_write_collection_of_enum_values():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_collection_of_enum_values(
        "officeLocation", [OfficeLocation.Dunhill, OfficeLocation.Oval]
    )
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"officeLocation": ["dunhill", "oval"]}'


def test_write_object_value(user_1):
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_object_value("user1", user_1)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"user1": {"id": "8f841f30-e6e3-439a-a812-ebd369559c36", '\
        '"updated_at": "2022-01-27T12:59:45.596117+00:00", "is_active": true}}'


def test_write_enum_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_enum_value("officeLocation", OfficeLocation.Dunhill)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"officeLocation": "dunhill"}'


def test_write_null_value():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_null_value("mobilePhone")
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"mobilePhone": null}'


def test_write_additional_data_value(user_1, user_2):
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_additional_data_value(
        {
            "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#users/$entity",
            "businessPhones": ["+1 205 555 0108"],
            "manager": user_1,
            "approvers": [user_1, user_2],
            "created_at": date(2022, 1, 27),
            "data": {
                "groups": [{
                    "friends": [user_2]
                }]
            },
            "pinnedItems": [None, None]
        }
    )
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == '{"@odata.context": '\
        '"https://graph.microsoft.com/v1.0/$metadata#users/$entity", '\
            '"businessPhones": ["+1 205 555 0108"], '\
            '"manager": {"id": "8f841f30-e6e3-439a-a812-ebd369559c36", '\
                '"updated_at": "2022-01-27T12:59:45.596117+00:00", "is_active": true}, '\
            '"approvers": [{"id": "8f841f30-e6e3-439a-a812-ebd369559c36", '\
                '"updated_at": "2022-01-27T12:59:45.596117+00:00", "is_active": true}, '\
                '{"display_name": "John Doe", "age": 32}], "created_at": "2022-01-27", '\
                '"data": {"groups": [{"friends": [{"display_name": "John Doe", "age": 32}]}]}, '\
                    '"pinnedItems": [null, null]}'


def test_write_composed_type_with_no_key(user_1):
    """Test that composed types (oneOf/union types) serialize correctly when using write_object_value with None key.

    This tests the fix for the bug where composed types that call write_object_value(None, inner_value)
    would serialize to {} instead of the actual object content.
    """
    from ..helpers.union_type import UnionType

    # Create a union type with a composed type inside
    union = UnionType()
    union.composed_type1 = user_1

    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.write_object_value(None, union)
    content = json_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')

    # The union type should serialize the inner user object, not an empty object
    assert content_string == '{"id": "8f841f30-e6e3-439a-a812-ebd369559c36", '\
        '"updated_at": "2022-01-27T12:59:45.596117+00:00", "is_active": true}'


def clear_is_active(value, writer):
    if isinstance(value, User):
        writer.write_null_value("is_active")


def test_on_start_writes_into_the_root_object():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.on_start_object_serialization = clear_is_active
    json_serialization_writer.write_object_value(None, User(mobile_phone="+1 234 567 891"))
    content = json_serialization_writer.get_serialized_content()
    assert json.loads(content) == {"is_active": None, "mobile_phone": "+1 234 567 891"}


def test_on_start_writes_into_the_nested_object():
    json_serialization_writer = JsonSerializationWriter()
    json_serialization_writer.on_start_object_serialization = clear_is_active
    team = Team(lead=User(mobile_phone="+1 234 567 891"))
    json_serialization_writer.write_object_value(None, team)
    content = json_serialization_writer.get_serialized_content()
    assert json.loads(content) == {"lead": {"is_active": None, "mobile_phone": "+1 234 567 891"}}


def test_timedelta_writer_rejects_native_wire_string():
    writer = JsonSerializationWriter()
    with pytest.raises(ValueError, match="Invalid timedelta string"):
        writer.write_timedelta_value("duration", "2:00:00")


def test_timedelta_writer_rejects_below_native_range():
    with pytest.raises(ValueError, match="Invalid timedelta string"):
        JsonSerializationWriter().write_timedelta_value("duration", "-P999999999DT1S")


def test_write_non_parsable_object_value_encodes_its_attributes():
    attributes = SimpleNamespace(
        created=datetime(2024, 1, 1, tzinfo=timezone.utc),
        id=UUID("8f841f30-e6e3-439a-a812-ebd369559c36"),
        nested=SimpleNamespace(day=date(2024, 1, 2)),
    )
    writer = JsonSerializationWriter()
    writer.write_additional_data_value({"info": attributes})

    assert json.loads(writer.get_serialized_content()) == {
        "info": {
            "created": "2024-01-01T00:00:00+00:00",
            "id": "8f841f30-e6e3-439a-a812-ebd369559c36",
            "nested": {
                "day": "2024-01-02"
            },
        }
    }
