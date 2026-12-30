import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional
from urllib.parse import parse_qs, unquote, urlsplit
from unittest.mock import Mock
from zoneinfo import ZoneInfo

import pytest

from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.date_utils import parse_timedelta_from_iso_format
from kiota_abstractions.headers_collection import HeadersCollection
from kiota_abstractions.method import Method
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.serialization import SerializationWriter

from .conftest import QueryParams, TestEnum


def test_initialization():
    """Tests initialization of the RequestInformation objects
    """
    request_info = RequestInformation()
    assert request_info
    assert not request_info.path_parameters
    assert not request_info.query_parameters
    assert not request_info.request_options
    assert not request_info.url_template
    assert not request_info.http_method
    assert not request_info.content
    assert request_info.headers is not None
    assert request_info.RAW_URL_KEY == 'request-raw-url'
    assert request_info.BINARY_CONTENT_TYPE == 'application/octet-stream'
    assert request_info.CONTENT_TYPE_HEADER == 'Content-Type'


@pytest.mark.parametrize(
    ("template", "value", "base_url"),
    [
        ("{+baseurl}/items/{id}", ".", "https://example.invalid/v1.0"),
        ("/items/{+id}", ".%2E", ""),
        ("items/{id:1}", ".x", ""),
        ("//example.invalid/items{/id*}", ["item", ".."], ""),
        ("https://example.invalid/items/.", "", ""),
        ("{+baseurl}/items", "", "https://example.invalid/v1.0/.."),
    ],
)
def test_rejects_dot_segments_in_expanded_template_path(template, value, base_url):
    request = RequestInformation(Method.GET, template, {"baseurl": base_url, "id": value})
    with pytest.raises(
        ValueError, match="The expanded URL template must not contain dot path segments"
    ):
        _ = request.url


def test_preserves_dotted_identifiers_encoded_data_query_values_and_fragments():
    request = RequestInformation(
        Method.GET, "/items/{id}/{encoded}{?filter}#{+fragment}", {
            "id": "a..b",
            "encoded": "%2e",
            "fragment": "/../"
        }
    )
    request.query_parameters["filter"] = ".."
    assert request.url == "/items/a..b/%252e?filter=..#/../"


@pytest.mark.parametrize("use_raw_parameter", [False, True])
def test_preserves_explicit_url_with_dot_segment(use_raw_parameter):
    url = "https://example.invalid/items/../leaf"
    request = RequestInformation()
    if use_raw_parameter:
        request.path_parameters[RequestInformation.RAW_URL_KEY] = url
    else:
        request.url = url
    assert request.url == url


def test_add_request_headers(mock_request_information):
    """Tests adding a request header with a string value
    """
    headers = HeadersCollection()
    headers.add("header1", "value1")
    headers.add("header2", "value2")
    mock_request_information.headers.add_all(headers)
    assert {"value1"} <= mock_request_information.headers.get("header1")
    assert {"value2"} <= mock_request_information.headers.get("header2")
    header2 = HeadersCollection()
    header2.add("header1", "value3")
    mock_request_information.headers.add_all(header2)
    assert {"value1", "value3"} <= mock_request_information.headers.get("header1")


def test_request_headers(mock_request_information):
    """Test the final request headers
    """
    headers = HeadersCollection()
    headers.add("header1", ["value1", "value2"])
    headers.add("header2", ["value3", "value4"])
    mock_request_information.headers.add_all(headers)
    assert "value1" in mock_request_information.request_headers["header1"]
    assert "value2" in mock_request_information.request_headers["header1"]
    assert "value3" in mock_request_information.request_headers["header2"]
    assert "value4" in mock_request_information.request_headers["header2"]
    headers2 = HeadersCollection()
    headers2.add("header1", ["value1", "value2", "value5", "value6"])
    mock_request_information.headers.add_all(headers2)
    assert "value5" in mock_request_information.request_headers["header1"]
    assert "value6" in mock_request_information.request_headers["header1"]

    # Ensure duplicates are removed
    assert len(mock_request_information.request_headers["header1"]
               ) == len("value1, value2, value5, value6")
    assert len(mock_request_information.request_headers["header2"]) == len("value3, value4")
    assert "value1" in mock_request_information.request_headers["header1"]
    assert "value1" not in mock_request_information.request_headers["header2"]
    assert "value3" in mock_request_information.request_headers["header2"]
    assert "value4" in mock_request_information.request_headers["header2"]


def test_remove_request_headers(mock_request_information):
    """Tests removing a request header
    """
    headers = HeadersCollection()
    headers.add("header1", "value1")
    headers.add("header2", "value2")
    mock_request_information.headers.add_all(headers)
    assert mock_request_information.headers.get("header1") == {"value1"}
    assert mock_request_information.headers.get("header2") == {"value2"}
    mock_request_information.headers.remove("header1")
    mock_request_information.headers.remove("header3")
    assert 'header1' not in mock_request_information.request_headers
    assert mock_request_information.headers.try_get("header2") == {"value2"}


def test_set_stream_content(mock_request_information):
    """Tests setting the stream content
    """
    mock_request_information.set_stream_content(b'stream')
    assert mock_request_information.content == b'stream'
    assert mock_request_information.headers.get("content-type") == {"application/octet-stream"}


def test_configure_empty_configuration(mock_request_information):
    """Tests configuring the request information
    """
    request_config = RequestConfiguration()
    mock_request_information.configure(request_config)
    assert not mock_request_information.headers.get_all()
    assert not mock_request_information.request_options
    assert not mock_request_information.query_parameters


def test_configure_request_configuration(mock_request_information):
    """Tests configuring the request information
    """

    @dataclass
    class CustomParams:
        filter: Optional[str] = None

        def get_query_parameter(self, original_name: Optional[str] = None) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if not original_name:
                raise TypeError("original_name cannot be null.")
            if original_name == "filter":
                return "%24filter"

    query_params = CustomParams(filter="query1")
    headers = HeadersCollection()
    headers.add("header1", "value1")
    headers.add("header2", "value2")

    request_config = RequestConfiguration(headers=headers, query_parameters=query_params)

    mock_request_information.configure(request_config)
    assert mock_request_information.headers.get("header1") == {"value1"}
    assert mock_request_information.headers.get("header2") == {"value2"}
    assert mock_request_information.query_parameters == {"%24filter": "query1"}
    assert not mock_request_information.request_options


def test_sets_boundary_on_multipart_request_body(
    mock_request_information, mock_request_adapter, mock_multipart_body, mock_serialization_writer,
    mock_serialization_writer_factory
):
    """Tests setting the boundary on a multipart request
    """
    mock_request_information.http_method = Method.POST
    mock_serialization_writer_factory.get_serialization_writer = Mock(
        return_value=mock_serialization_writer
    )
    mock_request_adapter.get_serialization_writer_factory = Mock(
        return_value=mock_serialization_writer_factory
    )
    mock_multipart_body.request_adapter = mock_request_adapter
    mock_request_information.set_content_from_parsable(
        mock_request_adapter, "multipart/form-data", mock_multipart_body
    )
    assert mock_multipart_body.boundary
    assert mock_request_information.headers.get("content-type") == {
        "multipart/form-data; boundary=" + mock_multipart_body.boundary
    }


def test_sets_content_from_a_list_of_scalars(
    mock_request_information, mock_request_adapter, mock_serialization_writer_factory
):
    writer = Mock(spec_set=SerializationWriter)
    writer.get_serialized_content.return_value = b"[1,2]"
    mock_serialization_writer_factory.get_serialization_writer = Mock(return_value=writer)
    mock_request_adapter.get_serialization_writer_factory = Mock(
        return_value=mock_serialization_writer_factory
    )
    mock_request_information.set_content_from_scalar(
        mock_request_adapter, "application/json", [1, 2]
    )
    writer.write_collection_of_primitive_values.assert_called_once_with(None, [1, 2])
    assert mock_request_information.content == b"[1,2]"


def test_sets_enum_value_in_query_parameters():
    """Tests setting enum values in query parameters
    """

    request_info = RequestInformation(Method.GET, "https://example.com/me{?dataset}")
    request_info.set_query_string_parameters_from_raw_object(QueryParams(TestEnum.VALUE1))
    assert request_info.url == "https://example.com/me?dataset=value1"


def test_sets_enum_values_in_query_parameters():
    """Tests setting enum values in query parameters
    """

    request_info = RequestInformation(Method.GET, "https://example.com/me{?dataset}")
    request_info.set_query_string_parameters_from_raw_object(
        QueryParams([TestEnum.VALUE1, TestEnum.VALUE2])
    )
    assert request_info.url == "https://example.com/me?dataset=value1%2Cvalue2"


def test_sets_enum_values_with_leading_none_in_query_parameters():
    """Tests that enum collections with leading None entries normalize to comma-joined enum values."""
    request_info = RequestInformation(Method.GET, "https://example.com/me{?dataset}")
    request_info.query_parameters["dataset"] = [None, TestEnum.VALUE1, TestEnum.VALUE2]
    assert request_info.url == "https://example.com/me?dataset=value1%2Cvalue2"


def test_sets_enum_values_with_trailing_none_in_query_parameters():
    """Tests that enum collections with trailing None entries normalize cleanly."""
    request_info = RequestInformation(Method.GET, "https://example.com/me{?dataset}")
    request_info.query_parameters["dataset"] = [TestEnum.VALUE1, None]
    assert request_info.url == "https://example.com/me?dataset=value1"


def test_sets_enum_values_with_interleaved_none_in_path_parameters():
    """Tests that path parameter enum collections with interleaved None normalize consistently."""
    request_info = RequestInformation(Method.GET, "https://example.com/{dataset}")
    request_info.path_parameters["dataset"] = [None, TestEnum.VALUE1, None, TestEnum.VALUE2]
    assert request_info.url == "https://example.com/value1%2Cvalue2"


def test_sets_enum_value_in_path_parameters():
    """Tests setting enum values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/{dataset}")
    request_info.path_parameters["dataset"] = TestEnum.VALUE1
    assert request_info.url == "https://example.com/value1"


def test_sets_enum_values_in_path_parameters():
    """Tests setting enum values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/{dataset}")
    request_info.path_parameters["dataset"] = [TestEnum.VALUE1, TestEnum.VALUE2]
    assert request_info.url == "https://example.com/value1%2Cvalue2"


def test_sets_uuid_values_in_path_parameters():
    """Tests setting uuid values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/values/{id}")
    request_info.path_parameters["id"] = uuid.UUID("123e4567-e89b-12d3-a456-426614174000")
    assert request_info.url == "https://example.com/values/123e4567-e89b-12d3-a456-426614174000"


def test_sets_bool_values_in_path_parameters():
    """Tests setting uuid values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/isTrue/{bool}")
    request_info.path_parameters["bool"] = True
    assert request_info.url == "https://example.com/isTrue/true"


def test_sets_datetime_values_in_path_parameters():
    """Tests setting datetime values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/daysFrom/{startDate}")
    request_info.path_parameters["startDate"] = datetime(
        year=2020, month=8, day=1, hour=0, minute=20, second=0, microsecond=0
    )
    assert request_info.url == "https://example.com/daysFrom/2020-08-01T00%3A20%3A00%2B00%3A00"


@pytest.mark.parametrize("fold", [0, 1])
@pytest.mark.parametrize("location", ["path", "query", "query_collection"])
def test_datetime_parameters_preserve_fold(fold, location):
    value = datetime(2020, 11, 1, 1, 30, tzinfo=ZoneInfo("America/New_York"), fold=fold)
    if location == "path":
        request_info = RequestInformation(Method.GET, "https://example.com/events/{at}")
        request_info.path_parameters["at"] = value
        actual = unquote(urlsplit(request_info.url).path).rsplit("/", 1)[-1]
    else:
        request_info = RequestInformation(Method.GET, "https://example.com/events{?at}")
        request_info.query_parameters["at"] = [value] if location == "query_collection" else value
        actual = parse_qs(urlsplit(request_info.url).query)["at"][0]
    assert actual == value.isoformat()


def test_sets_int_values_in_path_parameters():
    """Tests setting int values values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/valuesFromZero/{number}")
    request_info.path_parameters["number"] = 7
    assert request_info.url == "https://example.com/valuesFromZero/7"


def test_sets_date_only_values_in_path_parameters():
    """Tests setting date only values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/daysFrom/{startDate}")
    request_info.path_parameters["startDate"] = datetime(
        year=2020, month=8, day=1, hour=0, minute=20, second=0, microsecond=0
    ).date()
    assert request_info.url == "https://example.com/daysFrom/2020-08-01"


def test_sets_time_only_values_in_path_parameters():
    """Tests setting time only values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/daysFrom/{startDate}")
    request_info.path_parameters["startDate"] = datetime(
        year=2020, month=8, day=1, hour=0, minute=20, second=0, microsecond=0
    ).time()
    assert request_info.url == "https://example.com/daysFrom/00%3A20%3A00"


def test_sets_timedelta_values_in_path_parameters():
    """Tests setting duration values in path parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/reports(period={period})")
    request_info.path_parameters["period"] = timedelta(days=7)
    assert request_info.url == "https://example.com/reports(period=P7DT0.000000S)"


def test_sets_timedelta_values_in_query_parameters():
    """Tests setting duration values in query parameters
    """
    request_info = RequestInformation(Method.GET, "https://example.com/reports{?period,since*}")
    request_info.query_parameters["period"] = timedelta(hours=1, microseconds=5)
    request_info.query_parameters["since"] = [timedelta(days=1), timedelta(minutes=-30)]
    assert request_info.url == (
        "https://example.com/reports?period=P0DT3600.000005S"
        "&since=P1DT0.000000S&since=-P0DT1800.000000S"
    )
    period = parse_qs(urlsplit(request_info.url).query)["period"][0]
    assert parse_timedelta_from_iso_format(period) == timedelta(hours=1, microseconds=5)


def test_each_request_information_gets_its_own_path_parameters():
    first = RequestInformation(Method.GET, "{+baseurl}/users/{user%2Did}/messages")
    second = RequestInformation(Method.GET, "{+baseurl}/users/{user%2Did}/calendar")

    first.path_parameters["user%2Did"] = "alice"

    assert first.path_parameters is not second.path_parameters
    assert "user%2Did" not in second.path_parameters


def test_a_path_parameter_set_on_one_request_does_not_reach_another_url():
    first = RequestInformation(Method.GET, "{+baseurl}/users/{user%2Did}/messages")
    first.path_parameters.update(
        {
            "baseurl": "https://graph.microsoft.com/v1.0",
            "user%2Did": "alice"
        }
    )
    second = RequestInformation(Method.GET, "{+baseurl}/me/calendar")
    second.path_parameters["baseurl"] = "https://graph.microsoft.com/v1.0"

    assert first.url == "https://graph.microsoft.com/v1.0/users/alice/messages"
    assert second.path_parameters == {"baseurl": "https://graph.microsoft.com/v1.0"}


def test_passed_path_parameters_are_used_as_given():
    path_parameters = {"baseurl": "https://graph.microsoft.com/v1.0"}

    request_info = RequestInformation(Method.GET, "{+baseurl}/me", path_parameters)

    assert request_info.path_parameters is path_parameters


def test_setting_a_raw_url_does_not_clear_another_requests_path_parameters():
    templated = RequestInformation(Method.GET, "{+baseurl}/users/{user%2Did}/messages")
    templated.path_parameters.update(
        {
            "baseurl": "https://graph.microsoft.com/v1.0",
            "user%2Did": "bob"
        }
    )
    raw = RequestInformation(Method.GET)

    raw.url = "https://graph.microsoft.com/v1.0/me/messages?$skiptoken=abc"

    assert templated.url == "https://graph.microsoft.com/v1.0/users/bob/messages"


def test_setting_a_raw_url_leaves_the_passed_path_parameters_intact():
    """A request builder passes its own path parameters to every request it creates, so
    setting a raw url on one of those requests must not empty the builder's dict."""
    path_parameters = {"baseurl": "https://example.com", "user%2Did": "42"}
    template = "{+baseurl}/users/{user%2Did}"

    first = RequestInformation(Method.GET, template, path_parameters)
    first.url = "https://example.com/users/42?api_key=secret"

    assert first.url == "https://example.com/users/42?api_key=secret"
    assert first.path_parameters == {}
    assert path_parameters == {"baseurl": "https://example.com", "user%2Did": "42"}
    second = RequestInformation(Method.GET, template, path_parameters)
    assert second.url == "https://example.com/users/42"


def test_sets_empty_list_in_query_parameters():
    """Tests that setting an empty list does not emit a dangling key in the expanded URL."""
    request_info = RequestInformation(Method.GET, "https://example.com/me{?dataset*}")
    request_info.query_parameters["dataset"] = []
    assert request_info.url == "https://example.com/me"


def test_sets_uuid_collection_in_query_parameters():
    """Tests setting collection of UUIDs in query parameters expands without error."""
    id1 = uuid.UUID("123e4567-e89b-12d3-a456-426614174000")
    id2 = uuid.UUID("789e0123-e89b-12d3-a456-426614174001")
    request_info = RequestInformation(Method.GET, "https://example.com/values{?ids*}")
    request_info.query_parameters["ids"] = [id1, id2]
    assert request_info.url == (
        "https://example.com/values?ids=123e4567-e89b-12d3-a456-426614174000"
        "&ids=789e0123-e89b-12d3-a456-426614174001"
    )


def test_sets_tuple_and_set_in_query_parameters():
    """Tests setting tuple and set in query parameters expands properly."""
    request_info = RequestInformation(Method.GET, "https://example.com/values{?ids*}")
    request_info.query_parameters["ids"] = (1, 2)
    assert request_info.url == "https://example.com/values?ids=1&ids=2"


def test_sets_collection_with_none_elements_in_query_parameters():
    """Tests that collections containing None elements are sanitized without raising substitution errors."""
    request_info = RequestInformation(Method.GET, "https://example.com/values{?filter*}")
    request_info.query_parameters["filter"] = [None, "active", None, "pending"]
    assert request_info.url == "https://example.com/values?filter=active&filter=pending"


def test_sets_all_none_collection_in_query_parameters():
    """Tests that a collection with only None elements behaves like an empty collection and does not crash."""
    request_info = RequestInformation(Method.GET, "https://example.com/values{?filter*}")
    request_info.query_parameters["filter"] = [None, None]
    assert request_info.url == "https://example.com/values"


def test_sets_collection_with_none_elements_in_path_parameters():
    """Tests that path parameter collections filter None elements cleanly."""
    request_info = RequestInformation(Method.GET, "https://example.com/{segments}")
    request_info.path_parameters["segments"] = [None, "items", None]
    assert request_info.url == "https://example.com/items"


def test_set_content_from_scalar_bytes(
    mock_request_information, mock_request_adapter, mock_serialization_writer_factory
):
    """Tests set_content_from_scalar with bytes value."""
    writer = Mock(spec_set=SerializationWriter)
    writer.get_serialized_content.return_value = b"raw-bytes"
    mock_serialization_writer_factory.get_serialization_writer = Mock(return_value=writer)
    mock_request_adapter.get_serialization_writer_factory = Mock(
        return_value=mock_serialization_writer_factory
    )

    mock_request_information.set_content_from_scalar(
        mock_request_adapter, "application/octet-stream", b"raw-bytes"
    )
    writer.write_bytes_value.assert_called_once_with(None, b"raw-bytes")
    assert mock_request_information.content == b"raw-bytes"


def test_set_content_from_scalar_enum(
    mock_request_information, mock_request_adapter, mock_serialization_writer_factory
):
    """Tests set_content_from_scalar with Enum value."""
    writer = Mock(spec_set=SerializationWriter)
    writer.get_serialized_content.return_value = b"value1"
    mock_serialization_writer_factory.get_serialization_writer = Mock(return_value=writer)
    mock_request_adapter.get_serialization_writer_factory = Mock(
        return_value=mock_serialization_writer_factory
    )

    mock_request_information.set_content_from_scalar(
        mock_request_adapter, "text/plain", TestEnum.VALUE1
    )
    writer.write_enum_value.assert_called_once_with(None, TestEnum.VALUE1)
    assert mock_request_information.content == b"value1"


def test_remove_request_options_safe():
    """Tests remove_request_options handles missing keys and empty/None gracefully."""
    request_info = RequestInformation()
    opt = Mock()
    opt.get_key.return_value = "NonExistentKey"

    request_info.remove_request_options([opt])
    request_info.remove_request_options([])
    request_info.remove_request_options(None)


def test_create_parent_span_name():
    """Tests _create_parent_span_name with unencoded and encoded URI templates."""
    request_info = RequestInformation(Method.GET, "https://example.com/users")
    assert request_info._create_parent_span_name("GET") == "GET - https://example.com/users"

    request_info_encoded = RequestInformation(Method.GET, "https://example.com/users%20list")
    assert request_info_encoded._create_parent_span_name(
        "GET"
    ) == "GET - https://example.com/users list"

    request_info_none = RequestInformation(Method.GET)
    assert request_info_none._create_parent_span_name("GET") == "GET"


@pytest.mark.parametrize("value", ["", [""]], ids=["scalar", "list"])
def test_request_headers_preserve_empty_value(value):
    request_info = RequestInformation()
    request_info.headers.add("X-Label", value)
    assert request_info.request_headers == {"x-label": ""}
