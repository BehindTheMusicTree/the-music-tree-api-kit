import json

import pytest
from django.core.exceptions import DisallowedHost
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import IntegrityError
from rest_framework.exceptions import ErrorDetail, ParseError, UnsupportedMediaType, ValidationError

from the_music_tree_api_kit.view.error.ErrorResponse import ErrorResponse, _field_name_for_error_response


def _body(response):
    return json.loads(response.content)


def test_field_name_strips_app_metadata_prefix():
    assert _field_name_for_error_response("app_metadata_key.some_field") == "someField"
    assert _field_name_for_error_response("plain_field") == "plainField"


def test_get_error_code_variants():
    assert ErrorResponse._get_error_code({"unknown_fields": {"code": "bad"}}) == "bad"
    assert ErrorResponse._get_error_code(ErrorDetail("x", code="c1")) == "c1"
    assert ErrorResponse._get_error_code("plain", default_code="d") == "d"
    assert ErrorResponse._convert_fields_to_list([1, "a"]) == ["1", "a"]


def test_registered_exception_types_follow_registration():
    class _Custom(Exception):
        pass

    before = ErrorResponse._handler_registry[:]
    try:
        ErrorResponse.register_handler(_Custom, lambda exc: None)
        assert _Custom in ErrorResponse.get_registered_exception_types()
    finally:
        ErrorResponse._handler_registry[:] = before


@pytest.mark.parametrize(
    ("error", "expected"),
    [
        ('[{"message": "m", "code": "c"}]', ("m", "c")),
        ('{"message": "m", "code": "c"}', ("m", "c")),
        ("[not json", ("[not json", "invalid")),
        ({"message": "m", "code": "c"}, ("m", "c")),
        ({"message": "only"}, ("only", None)),
        (42, ("42", None)),
    ],
)
def test_parse_error_message_formats(error, expected):
    message, code = ErrorResponse._parse_error_message_from_various_error_formats(error)
    assert message == expected[0]
    if expected[1] is not None:
        assert code == expected[1] or expected[1] == "invalid"


def test_format_from_drf_validation_error_detail_wraps_scalars_and_lists():
    formatted = ErrorResponse._format_from_drf_validation_error_detail(
        {"first_field": "oops", "second_field": [{"message": "m", "code": "c"}]}
    )
    errors = (
        formatted["field_errors"]
        if "field_errors" in formatted
        else next(v for k, v in formatted.items() if isinstance(v, dict))
    )
    assert "firstField" in errors
    assert errors["secondField"] == [{"message": "m", "code": "c"}]


def test_integrity_error_maps_to_500():
    response = ErrorResponse.handle_exception(IntegrityError("dup"))
    assert response.status_code == 500


def test_unsupported_media_type_maps_to_415():
    response = ErrorResponse.handle_exception(UnsupportedMediaType("text/xml"))
    assert response.status_code == 415
    assert _body(response)["details"]["code"] == "unsupported_media_type"


@pytest.mark.parametrize("detail", ["Bad JSON", None])
def test_parse_error_maps_to_400(detail):
    exc = ParseError(detail) if detail else ParseError()
    response = ErrorResponse.handle_exception(exc)
    assert response.status_code == 400
    assert _body(response)["details"]["message"]


def test_parse_error_with_dict_detail():
    exc = ParseError()
    exc.detail = {"detail": "dict message", "code": "custom"}
    body = _body(ErrorResponse.handle_exception(exc))
    assert body["details"] == {"message": "dict message", "code": "custom"}


def test_unhandled_exception_maps_to_500():
    response = ErrorResponse.handle_exception(RuntimeError("boom"))
    assert response.status_code == 500
    assert _body(response)["details"]["code"] == "internal_error"


def test_disallowed_host_maps_to_400():
    response = ErrorResponse.handle_exception(DisallowedHost("bad host"))
    assert response.status_code == 400


@pytest.mark.parametrize(
    "exc",
    [
        ValidationError(["one", "two"]),
        ValidationError({"field_a": ["required"], "field_b": "nope"}),
        ValidationError("single"),
    ],
)
def test_drf_validation_errors_map_to_400(exc):
    response = ErrorResponse.handle_exception(exc)
    assert response.status_code == 400
    body = _body(response)
    assert body["success"] is False
    assert body["details"]


@pytest.mark.parametrize(
    "exc",
    [
        DjangoValidationError({"field_a": ["bad"]}),
        DjangoValidationError("simple message"),
        DjangoValidationError(["a", "b"]),
    ],
)
def test_django_validation_errors_format_directly(exc):
    response = ErrorResponse._from_validation_error(exc)
    assert response.status_code == 400
    assert _body(response)["details"]
