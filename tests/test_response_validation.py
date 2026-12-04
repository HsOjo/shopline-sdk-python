"""Acceptance tests for tolerant response validation."""

from __future__ import annotations

import re
import warnings
from typing import Dict, List, Optional, Tuple, Union

import pytest
from pydantic import (
    BaseModel,
    Field,
    RootModel,
    ValidationError,
    model_validator,
)

from shopline_sdk.models.customer import Customer
from shopline_sdk.response_validation import parse_response


class CustomerListResponse(BaseModel):
    items: List[Customer]


class NestedLocal(BaseModel):
    tags: List[str]
    pair: Tuple[int, int]
    mapping: Dict[str, int]
    optional_num: Optional[int]
    union_leaf: Union[int, str]


class ItemListResponse(BaseModel):
    items: List[NestedLocal]


class TupleLeaf(BaseModel):
    pair: Tuple[int, str]


class NestedChild(BaseModel):
    name: str
    count: int


class OptionalNested(BaseModel):
    child: Optional[NestedChild]


class NestedA(BaseModel):
    a: int


class NestedB(BaseModel):
    b: str


class UnionNested(BaseModel):
    choice: Union[NestedA, NestedB]


class RequiredModel(BaseModel):
    must: int


class AliasModel(BaseModel):
    oid: int = Field(alias="_id")


class SecretModel(BaseModel):
    count: int


class TwoBad(BaseModel):
    first: int
    second: bool


INVARIANT_CALLS = {"n": 0}


class InvariantModel(BaseModel):
    low: int
    high: int
    label: str

    @model_validator(mode="after")
    def _check_ordering(self) -> "InvariantModel":
        INVARIANT_CALLS["n"] += 1
        if self.low > self.high:
            raise ValueError("low must not exceed high")
        return self


class InvariantOuter(BaseModel):
    child: InvariantModel
    other: str


class StringList(RootModel[List[str]]):
    pass


PATH_RE = re.compile(
    r"items(?:\.40|\[40\])\.created_by_channel", re.IGNORECASE
)


def _capture_warnings(callable_):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = callable_()
    return result, [w for w in caught if issubclass(w.category, Warning)]


def _message(warning) -> str:
    return str(warning.message)


def _mentions_type(message: str, *names: str) -> bool:
    low = message.lower()
    return any(name.lower() in low for name in names)


def test_valid_customer_matches_model_validate_without_warning():
    payload = {
        "id": "cus_123",
        "name": "Ada",
        "email": "ada@example.com",
        "order_count": 7,
        "created_by_channel": "web",
        "tags": ["vip", "eu"],
    }

    result, caught = _capture_warnings(
        lambda: parse_response(Customer, payload, operation="customer.get")
    )

    assert isinstance(result, Customer)
    assert result.model_dump() == Customer.model_validate(payload).model_dump()
    assert caught == []


def test_customer_direct_leaf_failure_keeps_model_and_raw_value():
    result, caught = _capture_warnings(
        lambda: parse_response(
            Customer,
            {"id": "c2", "email": 123},
            operation="GET /customers/search",
        )
    )

    assert isinstance(result, Customer)
    assert result.id == "c2"
    assert result.email == 123
    assert len(caught) == 1


def test_customer_list_tolerates_single_bad_leaf():
    items = [
        {
            "id": f"cus_{i}",
            "name": f"name_{i}",
            "order_count": i,
            "created_by_channel": f"channel_{i}",
        }
        for i in range(41)
    ]
    bad_value = {"unexpected": "shape", "n": 1}
    items[40]["created_by_channel"] = bad_value

    result, caught = _capture_warnings(
        lambda: parse_response(
            CustomerListResponse,
            {"items": items},
            operation="customers.list",
        )
    )

    assert isinstance(result, CustomerListResponse)
    assert isinstance(result.items, list)
    assert len(result.items) == 41

    bad = result.items[40]
    assert isinstance(bad, Customer)
    assert bad.created_by_channel == bad_value

    for idx in (0, 1, 39):
        good = result.items[idx]
        assert isinstance(good, Customer)
        assert good.id == f"cus_{idx}"
        assert good.name == f"name_{idx}"
        assert good.order_count == idx
        assert good.created_by_channel == f"channel_{idx}"

    assert len(caught) == 1
    message = _message(caught[0])
    assert "customers.list" in message
    assert PATH_RE.search(message), message
    assert _mentions_type(message, "str", "string")
    assert _mentions_type(message, "int", "integer", "dict", "object")


def test_multiple_errors_emit_single_warning_without_raw_value():
    payload = {
        "first": {"nested": "VALUE_MARKER_9f"},
        "second": "SECOND_SECRET_MARKER",
    }

    result, caught = _capture_warnings(
        lambda: parse_response(TwoBad, payload, operation="secret.op")
    )

    assert isinstance(result, TwoBad)
    assert len(caught) == 1, [str(w.message) for w in caught]
    message = _message(caught[0])
    assert "secret.op" in message
    assert re.search(r"(first|second)", message)
    assert _mentions_type(message, "int", "integer", "bool", "boolean")
    assert "VALUE_MARKER_9f" not in message
    assert "SECOND_SECRET_MARKER" not in message


def test_single_error_warns_with_path_expected_and_actual_types():
    payload = {"count": "SUPER_SECRET_COUNT_42"}

    _, caught = _capture_warnings(
        lambda: parse_response(SecretModel, payload, operation="secret.get")
    )

    assert len(caught) == 1
    message = _message(caught[0])
    assert "secret.get" in message
    assert "count" in message
    assert _mentions_type(message, "int", "integer")
    assert _mentions_type(message, "str", "string")
    assert "SUPER_SECRET_COUNT_42" not in message


def test_nested_containers_preserve_structure_and_raw_failed_leaves():
    payload = {
        "items": [
            {
                "tags": ["ok", 123],
                "pair": [1, 2],
                "mapping": {"good": 1, "bad": "NOT_AN_INT"},
                "optional_num": {"nested": "value"},
                "union_leaf": {"weird": True},
            }
        ]
    }

    result, caught = _capture_warnings(
        lambda: parse_response(ItemListResponse, payload, operation="items.list")
    )

    assert isinstance(result, ItemListResponse)
    assert isinstance(result.items, list)
    assert len(result.items) == 1

    item = result.items[0]
    assert isinstance(item, NestedLocal)

    assert isinstance(item.tags, list)
    assert item.tags[0] == "ok"
    assert item.tags[1] == 123

    assert item.pair == (1, 2)
    assert isinstance(item.mapping, dict)
    assert item.mapping["good"] == 1
    assert item.mapping["bad"] == "NOT_AN_INT"
    assert item.optional_num == {"nested": "value"}
    assert item.union_leaf == {"weird": True}

    assert len(caught) == 1


def test_tuple_element_failure_keeps_tuple_and_raw_leaf():
    bad = {"unexpected": "shape"}
    result, caught = _capture_warnings(
        lambda: parse_response(
            TupleLeaf, {"pair": [bad, "ok"]}, operation="tuple.leaf"
        )
    )

    assert isinstance(result.pair, tuple)
    assert result.pair[0] == bad
    assert result.pair[1] == "ok"
    assert isinstance(result.pair[1], str)
    assert len(caught) == 1


def test_optional_nested_model_leaf_failure_stays_model():
    bad = {"unexpected": "shape"}
    result, caught = _capture_warnings(
        lambda: parse_response(
            OptionalNested,
            {"child": {"name": "ok", "count": bad}},
            operation="optional.leaf",
        )
    )

    assert isinstance(result.child, NestedChild)
    assert result.child.name == "ok"
    assert result.child.count == bad
    assert len(caught) == 1


def test_union_nested_model_leaf_failure_stays_model():
    result, caught = _capture_warnings(
        lambda: parse_response(
            UnionNested, {"choice": {"b": 123}}, operation="union.leaf"
        )
    )

    assert isinstance(result.choice, NestedB)
    assert result.choice.b == 123
    assert len(caught) == 1
    message = _message(caught[0])
    assert "choice" in message and "b" in message
    assert _mentions_type(message, "int", "integer")
    assert "NoneType" not in message


def test_list_union_branch_warning_uses_actual_type():
    class ListUnion(BaseModel):
        values: List[Union[NestedA, NestedB]]

    result, caught = _capture_warnings(
        lambda: parse_response(
            ListUnion, {"values": [{"b": 7}]}, operation="union.list"
        )
    )

    assert isinstance(result.values[0], NestedB)
    assert result.values[0].b == 7
    assert len(caught) == 1
    message = _message(caught[0])
    assert _mentions_type(message, "int", "integer")
    assert "NoneType" not in message


def test_union_with_no_matching_branch_still_raises():
    with pytest.raises(ValidationError):
        parse_response(UnionNested, {"choice": {}}, operation="union.empty")


def test_outer_nested_invariant_with_sibling_type_error_raises():
    with pytest.raises(ValidationError):
        parse_response(
            InvariantOuter,
            {
                "child": {"low": 5, "high": 1, "label": "ok"},
                "other": {"unexpected": "shape"},
            },
            operation="outer.invariant",
        )


@pytest.mark.parametrize("payload", [[], "not-an-object", 42])
def test_root_structure_error_raises_validation_error(payload):
    with pytest.raises(ValidationError):
        parse_response(RequiredModel, payload, operation="root.check")


def test_missing_required_field_raises_validation_error():
    with pytest.raises(ValidationError):
        parse_response(RequiredModel, {}, operation="required.check")


def test_invariant_validator_runs_even_when_sibling_leaf_is_relaxed():
    INVARIANT_CALLS["n"] = 0
    payload = {"low": 1, "high": 2, "label": {"not": "a string"}}

    result, caught = _capture_warnings(
        lambda: parse_response(InvariantModel, payload, operation="invariant.ok")
    )

    assert INVARIANT_CALLS["n"] >= 1
    assert isinstance(result, InvariantModel)
    assert result.low == 1
    assert result.high == 2
    assert result.label == {"not": "a string"}
    assert len(caught) == 1


def test_invalid_invariant_still_raises():
    with pytest.raises(ValidationError):
        parse_response(
            InvariantModel,
            {"low": 5, "high": 1, "label": "ok"},
            operation="invariant.bad",
        )


def test_invalid_invariant_raises_even_with_relaxed_leaf():
    with pytest.raises(ValidationError):
        parse_response(
            InvariantModel,
            {"low": 5, "high": 1, "label": {"not": "a string"}},
            operation="invariant.bad.leaf",
        )


def test_type_annotated_list_of_local_models_tolerates_bad_leaf():
    payload = [
        {
            "tags": ["a"],
            "pair": [1, 2],
            "mapping": {"k": 1},
            "optional_num": None,
            "union_leaf": 3,
        },
        {
            "tags": [123],
            "pair": [3, 4],
            "mapping": {"k": 2},
            "optional_num": 7,
            "union_leaf": "ok",
        },
    ]

    result, caught = _capture_warnings(
        lambda: parse_response(List[NestedLocal], payload, operation="adapter.list")
    )

    assert isinstance(result, list)
    assert len(result) == 2
    assert isinstance(result[0], NestedLocal)
    assert isinstance(result[1], NestedLocal)
    assert result[1].tags == [123]
    assert result[1].pair == (3, 4)
    assert len(caught) == 1


def test_alias_field_failing_leaf_preserves_raw_value():
    raw = {"unexpected": ["shape", 1]}
    result, caught = _capture_warnings(
        lambda: parse_response(AliasModel, {"_id": raw}, operation="alias.get")
    )

    assert isinstance(result, AliasModel)
    assert result.oid == raw
    assert len(caught) == 1
    message = _message(caught[0])
    assert "alias.get" in message
    assert "_id" in message or "oid" in message


def test_root_model_list_root_tolerates_invalid_element():
    result, caught = _capture_warnings(
        lambda: parse_response(StringList, ["a", 123], operation="rootmodel")
    )

    assert isinstance(result, StringList)
    assert isinstance(result.root, list)
    assert result.root[0] == "a"
    assert result.root[1] == 123
    assert len(caught) == 1
