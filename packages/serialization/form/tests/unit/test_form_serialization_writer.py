from enum import Enum, IntEnum, IntFlag
from types import SimpleNamespace
from uuid import UUID
from urllib.parse import parse_qs, unquote_plus
import pytest
from kiota_abstractions.serialization import Parsable

from datetime import datetime, timedelta, date, time
from kiota_serialization_form.form_parse_node import FormParseNode
from kiota_serialization_form.form_serialization_writer import FormSerializationWriter
from ..helpers import TestEntity, TestEnum


@pytest.mark.parametrize("value", [
    " padded ", "leading ", " trailing", " \t\r\n", "\u2003café\u2003", "plain",
])
def test_write_str_value_preserves_whitespace(value):
    writer = FormSerializationWriter()
    writer.write_str_value("label", value)
    assert parse_qs(writer.get_serialized_content().decode("utf-8"))["label"] == [value]


@pytest.mark.parametrize("key", [" field", "field ", " \t\r\n", "\u2003field\u2003", "ordinary", "a+b&c"])
def test_write_str_value_preserves_field_name(key):
    writer = FormSerializationWriter()
    writer.write_str_value("field", "first")
    writer.write_str_value(key, "second")
    content = writer.get_serialized_content().decode("utf-8")
    assert parse_qs(content) == {"field": ["first"], key: ["second"]}
    node = FormParseNode(content).get_child_node(key)
    assert node is not None
    assert node.get_str_value() == "second"


@pytest.mark.parametrize("key", [" field ", "\u2003field\u2003", "field"])
def test_write_object_value_preserves_field_name(key):
    writer = FormSerializationWriter()
    writer.write_object_value(key, TestEntity(office_location="desk"))
    assert parse_qs(writer.get_serialized_content().decode("utf-8")) == {
        key: ["officeLocation=desk"]
    }


@pytest.mark.parametrize("key", [" field ", "\u2003field\u2003", "field"])
def test_write_non_parsable_object_value_preserves_field_name(key):
    writer = FormSerializationWriter()
    writer.write_non_parsable_object_value(key, SimpleNamespace(label="desk"))
    assert parse_qs(writer.get_serialized_content().decode("utf-8")) == {key: ["label=desk"]}


@pytest.mark.parametrize("value", [None, ""])
def test_write_str_value_still_omits_absent_or_empty_values(value):
    writer = FormSerializationWriter()
    writer.write_str_value("first", "present")
    writer.write_str_value("label", value)
    assert writer.get_serialized_content() == b"first=present"


@pytest.fixture
def user_1():
    user = TestEntity()
    user.created_date_time = datetime.fromisoformat("2022-01-27T12:59:45.596117+00:00")
    user.work_duration  = timedelta(seconds=7200)
    user.birthday = date(year=2000,month=9,day=4)
    user.start_work_time = time(hour=8, minute=0, second=0)
    user.id = UUID("8f841f30-e6e3-439a-a812-ebd369559c36")
    user.numbers = [TestEnum.One, TestEnum.Eight]
    user.device_names = ["device1", "device2"]
    user.additional_data = {
        "otherPhones": ["123456789","987654321"],
        "mobilePhone": None,
        "accountEnabled": False,
        "jobTitle": "Auditor",
        "intValue": 1,
        "floatValue": 3.14,
    }
    return user


def test_write_str_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_str_value("displayName", "Adele Vance")
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "displayName=Adele+Vance"


def test_write_bool_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_bool_value("isActive", False)
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "isActive=false"


def test_write_int_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_int_value("count", 0)
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "count=0"


def test_write_float_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_float_value("gpa", 0.0)
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "gpa=0.0"


def test_write_uuid_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_uuid_value("id", UUID("8f841f30-e6e3-439a-a812-ebd369559c36"))
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "id=8f841f30-e6e3-439a-a812-ebd369559c36"
    
def test_write_uuid_value_with_valid_string():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_uuid_value("id", "8f841f30-e6e3-439a-a812-ebd369559c36")
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "id=8f841f30-e6e3-439a-a812-ebd369559c36"
    
def test_write_datetime_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_datetime_value("updatedAt", datetime(2022, 1, 27, 12, 59, 45, 596117))
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "updatedAt=2022-01-27T12%3A59%3A45.596117"
    
def test_write_datetime_value_valid_string():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_datetime_value(
        "updatedAt", "2022-01-27T12:59:45.596117"
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "updatedAt=2022-01-27T12%3A59%3A45.596117"
    

@pytest.mark.parametrize("value, expected", [
    (timedelta(days=2, microseconds=1), "P2DT0.000001S"),
    (timedelta(microseconds=-1), "-P0DT0.000001S"),
    (timedelta.max, "P999999999DT86399.999999S"),
    (timedelta.min, "-P999999999DT0.000000S"),
    (timedelta(0), "P0DT0.000000S"),
])
def test_iso_timedelta_wire_roundtrip(value, expected):
    writer = FormSerializationWriter()
    writer.write_timedelta_value("duration", value)
    content = writer.get_serialized_content()
    assert expected.encode() in content
    node = FormParseNode(content.decode('utf-8')).get_child_node("duration")
    assert node.get_timedelta_value() == value


def test_write_timedelta_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_timedelta_value(
        "diff", timedelta(seconds=7200))
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "diff=P0DT7200.000000S"
    

def test_write_date_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_date_value("birthday", date(2000, 9, 4))
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "birthday=2000-09-04"

def test_write_time_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_time_value(
        "time",
        datetime.fromisoformat('2022-01-27T12:59:45.596117').time()
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "time=12%3A59%3A45.596117"
    
def test_write_bytes_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_bytes_value(
        "message", b"Hello world"
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "message=SGVsbG8gd29ybGQ%3D"
    
def test_write_collection_of_primitive_values():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_collection_of_primitive_values(
        "numbers", [1, 2.0, "3"]
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "numbers=1&numbers=2.0&numbers=3"
    
def test_write_collection_of_enum_values():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_collection_of_enum_values(
        "numbers", [TestEnum.Four, TestEnum.Eight]
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "numbers=four&numbers=eight"
    
def test_write_enum_value():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_enum_value(
        "number", TestEnum.Four
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "number=four"
    
def test_write_enum_value_multiple():
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_enum_value(
        "number", [TestEnum.Four, TestEnum.Eight]
    )
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == "number=four%2Ceight"
    
def test_write_collection_of_object_values():
    form_serialization_writer = FormSerializationWriter()
    with pytest.raises(Exception) as excinfo:
        form_serialization_writer.write_collection_of_object_values(
            "users", [user_1]
        )
    assert "Form serialization does not support collections." in str(excinfo.value)
    
    
def test_write_object_value(user_1):
    form_serialization_writer = FormSerializationWriter()
    form_serialization_writer.write_object_value("user", user_1)
    content = form_serialization_writer.get_serialized_content()
    content_string = content.decode('utf-8')
    assert content_string == (
        "user=id=8f841f30-e6e3-439a-a812-ebd369559c36&"
        "deviceNames=device1&deviceNames=device2&"
        "numbers=one%2Ceight&"
        "workDuration=P0DT7200.000000S&"
        "birthDay=2000-09-04&"
        "startWorkTime=08%3A00%3A00&"
        "createdDateTime=2022-01-27T12%3A59%3A45.596117%2B00%3A00&"
        "otherPhones=123456789&otherPhones=987654321&"
        "accountEnabled=false&"
        "jobTitle=Auditor&"
        "intValue=1&"
        "floatValue=3.14"
    )


@pytest.mark.parametrize("value, expected", [
    (False, b"custom=false"),
    (0, b"custom=0"),
    (0.0, b"custom=0.0"),
    (True, b"custom=true"),
    (1, b"custom=1"),
    (1.5, b"custom=1.5"),
    (None, b""),
    ("", b""),
    ([], b""),
])
def test_write_additional_data_preserves_false_and_zero(value, expected):
    writer = FormSerializationWriter()
    writer.write_object_value(None, TestEntity(additional_data={"custom": value}))
    assert writer.get_serialized_content() == expected


def test_write_additional_data_false_and_zero_after_existing_field():
    writer = FormSerializationWriter()
    writer.write_str_value("first", "present")
    writer.write_object_value(
        None, TestEntity(additional_data={"enabled": False, "count": 0, "ratio": 0.0})
    )
    assert writer.get_serialized_content() == b"first=present&enabled=false&count=0&ratio=0.0"


@pytest.mark.parametrize("key", [None, ""])
def test_write_root_object_value(key):
    entity = TestEntity(additional_data={"body": "example", "title": "a&b"})
    writer = FormSerializationWriter()
    writer.write_object_value(key, entity)
    assert writer.get_serialized_content() == b"body=example&title=a%26b"


def test_write_root_object_after_existing_field():
    entity = TestEntity(additional_data={"body": "example"})
    writer = FormSerializationWriter()
    writer.write_str_value("first", "value")
    writer.write_object_value(None, entity)
    assert writer.get_serialized_content() == b"first=value&body=example"


def test_write_root_object_with_additional_values():
    entity = TestEntity(additional_data={"body": "example"})
    additional = TestEntity(additional_data={"title": "example title"})
    writer = FormSerializationWriter()
    writer.write_object_value(None, entity, additional)
    assert writer.get_serialized_content() == b"body=example&title=example+title"


def test_write_empty_root_object():
    writer = FormSerializationWriter()
    writer.write_object_value(None, TestEntity())
    assert writer.get_serialized_content() == b""


@pytest.mark.parametrize("key", [None, ""])
def test_write_empty_root_object_between_fields(key):
    writer = FormSerializationWriter()
    writer.write_str_value("first", "value")
    writer.write_object_value(key, TestEntity())
    assert writer.get_serialized_content() == b"first=value"
    writer.write_object_value(None, TestEntity(additional_data={"last": "value"}))
    assert writer.get_serialized_content() == b"first=value&last=value"


def test_write_empty_named_object_after_existing_field():
    writer = FormSerializationWriter()
    writer.write_str_value("first", "value")
    writer.write_object_value("empty", TestEntity())
    assert writer.get_serialized_content() == b"first=value&empty="


class EscapedEnum(Enum):
    VALUE = "a&b+c"


class NumericEnum(IntEnum):
    ZERO = 0
    ONE = 1


class NumericFlag(IntFlag):
    NONE = 0
    ONE = 1


@pytest.mark.parametrize("value, expected", [
    (TestEnum.One, b"custom=one"),
    (EscapedEnum.VALUE, b"custom=a%26b%2Bc"),
    (NumericEnum.ZERO, b"custom=0"),
    (NumericEnum.ONE, b"custom=1"),
    (NumericFlag.NONE, b"custom=0"),
    (NumericFlag.ONE, b"custom=1"),
])
@pytest.mark.parametrize("route", ["typed", "additional", "model"])
def test_enum_values_preserve_wire_values(value, expected, route):
    writer = FormSerializationWriter()
    if route == "typed":
        writer.write_enum_value("custom", value)
    elif route == "additional":
        writer.write_additional_data_value({"custom": value})
    else:
        writer.write_object_value(None, TestEntity(additional_data={"custom": value}))
    assert writer.get_serialized_content() == expected


@pytest.mark.parametrize("value", [None, []])
def test_enum_writer_still_omits_absent_or_empty_values(value):
    writer = FormSerializationWriter()
    writer.write_str_value("first", "present")
    writer.write_enum_value("custom", value)
    assert writer.get_serialized_content() == b"first=present"


@pytest.mark.parametrize("key", [None, ""])
def test_enum_writer_still_omits_missing_keys(key):
    writer = FormSerializationWriter()
    writer.write_enum_value(key, NumericEnum.ZERO)
    assert writer.get_serialized_content() == b""


def test_additional_data_enum_collection_preserves_zero_and_separators():
    writer = FormSerializationWriter()
    writer.write_str_value("first", "present")
    writer.write_object_value(
        None, TestEntity(additional_data={"custom": [NumericEnum.ZERO, NumericEnum.ONE]})
    )
    assert writer.get_serialized_content() == b"first=present&custom=0&custom=1"

def test_write_zero_timedelta_value():
    writer = FormSerializationWriter()
    writer.write_timedelta_value("duration", timedelta(0))
    assert writer.get_serialized_content() == b"duration=P0DT0.000000S"


def test_write_any_value_bytes():
    writer = FormSerializationWriter()
    writer.write_any_value("data", b"binary")
    assert writer.get_serialized_content() == b"data=YmluYXJ5"


def test_write_collection_of_primitive_values_bytes():
    writer = FormSerializationWriter()
    writer.write_collection_of_primitive_values("files", [b"first", b"second"])
    assert writer.get_serialized_content() == b"files=Zmlyc3Q%3D&files=c2Vjb25k"

def test_write_additional_data_with_bytes():
    writer = FormSerializationWriter()
    writer.write_object_value(
        None, TestEntity(additional_data={"certificate": b"sample-bytes"})
    )
    assert writer.get_serialized_content() == b"certificate=c2FtcGxlLWJ5dGVz"


def test_write_additional_data_with_bytes_collection():
    writer = FormSerializationWriter()
    writer.write_object_value(
        None, TestEntity(additional_data={"certs": [b"cert1", b"cert2"]})
    )
    assert writer.get_serialized_content() == b"certs=Y2VydDE%3D&certs=Y2VydDI%3D"


def test_write_object_value_lifecycle_with_falsy_object():
    class FalsyEntity(TestEntity):
        def __bool__(self):
            return False

    writer = FormSerializationWriter()
    events = []
    writer.on_before_object_serialization = lambda obj: events.append("before")
    writer.on_start_object_serialization = lambda obj, w: events.append("start")
    writer.on_after_object_serialization = lambda obj: events.append("after")

    entity = FalsyEntity(additional_data={"name": "test"})
    writer.write_object_value(None, entity)
    assert events == ["before", "start", "after"]
    assert writer.get_serialized_content() == b"name=test"


def test_zero_timedelta_entity_round_trip():
    writer = FormSerializationWriter()
    entity = TestEntity(work_duration=timedelta(0))
    writer.write_object_value(None, entity)
    content = writer.get_serialized_content()
    assert content == b"workDuration=P0DT0.000000S"

    parse_node = FormParseNode(content.decode("utf-8"))
    deserialized = parse_node.get_object_value(TestEntity)
    assert deserialized.work_duration == timedelta(0)


class _Address(Parsable):

    def get_field_deserializers(self):
        return {}

    def serialize(self, writer):
        writer.write_str_value("city", "Paris & Co")
        writer.write_str_value("zip", "75001")


class _PersonWithoutAddress(Parsable):

    def get_field_deserializers(self):
        return {}

    def serialize(self, writer):
        writer.write_str_value("name", "bob")
        writer.write_object_value("address", None)
        writer.write_str_value("role", "admin")


class _AddressWrapper(Parsable):

    def get_field_deserializers(self):
        return {}

    def serialize(self, writer):
        # Union and intersection wrappers write their member without a key.
        writer.write_object_value(None, _Address())


class _Person(Parsable):

    def get_field_deserializers(self):
        return {}

    def serialize(self, writer):
        writer.write_str_value("name", "bob")
        writer.write_object_value("address", _Address())


@pytest.mark.parametrize("key", [None, "person"])
def test_write_nested_object_value_raises(key):
    writer = FormSerializationWriter()
    with pytest.raises(Exception, match="Form serialization does not support nested objects."):
        writer.write_object_value(key, _Person())


def test_write_unset_nested_object_value_writes_empty_field():
    writer = FormSerializationWriter()
    writer.write_object_value(None, _PersonWithoutAddress())
    assert writer.get_serialized_content() == b"name=bob&address=&role=admin"


def test_write_keyless_composed_object_value_writes_its_fields():
    writer = FormSerializationWriter()
    writer.write_object_value(None, _AddressWrapper())
    assert writer.get_serialized_content() == b"city=Paris+%26+Co&zip=75001"


def test_writer_is_usable_after_rejecting_nested_object():
    writer = FormSerializationWriter()
    with pytest.raises(Exception, match="Form serialization does not support nested objects."):
        writer.write_object_value("person", _Person())
    writer.write_object_value("address", _Address())
    assert writer.get_serialized_content() == b"address=city=Paris+%26+Co&zip=75001"


@pytest.mark.parametrize("key, expected", [
    ("item", b"city=Paris&item=city=null"),
    (None, b"city=Paris&city=null"),
    ("", b"city=Paris&city=null"),
])
@pytest.mark.parametrize("additional", [False, True])
def test_start_hook_writes_to_the_object_writer(key, expected, additional):
    hook_writers = []
    model_writers = []

    class Entity(TestEntity):
        def serialize(self, writer):
            model_writers.append(writer)

    def on_start(obj, writer):
        hook_writers.append(writer)
        writer.write_null_value("city")

    entity = Entity()
    writer = FormSerializationWriter()
    writer.write_str_value("city", "Paris")
    writer.on_start_object_serialization = on_start
    if additional:
        writer.write_object_value(key, None, entity)
    else:
        writer.write_object_value(key, entity)

    assert writer.get_serialized_content() == expected
    assert len(hook_writers) == len(model_writers) == 1
    assert hook_writers[0] is model_writers[0]
    assert hook_writers[0] is not writer


def test_start_hook_preserves_field_order_for_merged_values():
    first = TestEntity(additional_data={"first": "one"})
    second = TestEntity(additional_data={"second": "two"})
    writer = FormSerializationWriter()
    writer.write_str_value("outer", "value")
    writer.on_start_object_serialization = (
        lambda obj, out: out.write_null_value("firstNull" if obj is first else "secondNull")
    )
    writer.write_object_value(None, first, second)
    assert writer.get_serialized_content() == (
        b"outer=value&firstNull=null&first=one&secondNull=null&second=two"
    )


@pytest.mark.parametrize("key", ["item", None])
@pytest.mark.parametrize("failure_stage", ["hook", "serialize"])
def test_start_hook_does_not_leak_when_second_merged_value_fails(key, failure_stage):

    class FailingEntity(TestEntity):

        def serialize(self, writer):
            writer.write_str_value("second", "two")
            raise ValueError("second value failed")

    first = TestEntity(additional_data={"first": "one"})
    second = FailingEntity()

    def on_start(obj, out):
        out.write_null_value("firstNull" if obj is first else "secondNull")
        if obj is second and failure_stage == "hook":
            raise ValueError("second value failed")

    writer = FormSerializationWriter()
    writer.write_str_value("outer", "keep")
    writer.on_start_object_serialization = on_start
    with pytest.raises(ValueError, match="second value failed"):
        writer.write_object_value(key, first, second)
    assert writer.get_serialized_content() == b"outer=keep"

    writer.on_start_object_serialization = None
    writer.write_object_value("retry", TestEntity(additional_data={"one": "1"}))
    assert writer.get_serialized_content() == b"outer=keep&retry=one=1"
