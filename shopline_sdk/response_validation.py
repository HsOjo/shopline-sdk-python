"""Tolerant response parsing for the Shopline SDK.

The public entry point is :func:`parse_response`.  It first validates the
payload exactly as Pydantic would (the "lax" fast path).  Only when that
fails because of field/container level type mismatches does it build a
slightly relaxed copy of the response type and try once more.  Structural
problems (missing required fields, extra fields, errors at the root of the
response, custom validators that fail) are never masked.
"""

from __future__ import annotations

import collections.abc
import copy
import sys
import types
import typing
import warnings
from typing import Any, Dict, List, Optional, Tuple, Union

from pydantic import (
    BaseModel,
    PydanticUserError,
    RootModel,
    TypeAdapter,
    ValidationError,
    create_model,
)

__all__ = ["parse_response"]

_adapter_cache: Dict[Any, TypeAdapter[Any]] = {}
_dynamic_cache: Dict[Any, Any] = {}
_dynamic_counter = 0
_MISSING = object()
_HARD = object()


def _strip_error(error: Dict[str, Any], count: int = 1) -> Dict[str, Any]:
    loc = tuple(error.get("loc", ()))
    orig = tuple(error.get("_orig_loc", loc))
    return {**error, "loc": loc[count:], "_orig_loc": orig}


def _mark_used(used: List[Dict[str, Any]], error: Dict[str, Any]) -> None:
    loc = tuple(error.get("_orig_loc", error.get("loc", ())))
    used.append(
        {
            "loc": loc,
            "type": error.get("type"),
            "msg": error.get("msg"),
            "ctx": error.get("ctx"),
        }
    )


def _cached_adapter(tp: Any) -> TypeAdapter[Any]:
    try:
        return _adapter_cache[tp]
    except (KeyError, TypeError):
        pass
    adapter = TypeAdapter(tp)
    try:
        _adapter_cache[tp] = adapter
    except TypeError:
        pass
    return adapter


def _is_type_error(error: typing.Mapping[str, Any]) -> bool:
    etype = error.get("type", "")
    if etype in {"missing", "extra_forbidden"}:
        return False
    if etype in {"value_error", "assertion_error"}:
        return False
    return etype.endswith("_type") or etype.endswith("_parsing") or etype in {
        "dict_type",
        "list_type",
        "tuple_type",
        "set_type",
        "string_type",
        "bytes_type",
        "int_type",
        "float_type",
        "bool_type",
        "none_required",
        "model_type",
        "model_attributes_type",
        "dataclass_type",
        "is_instance_of",
    }


def _fmt_loc(loc: Tuple[Any, ...]) -> str:
    out = ""
    for part in loc:
        if isinstance(part, int):
            out += f"[{part}]"
        elif isinstance(part, str) and part.isdigit():
            out += f".{part}"
        elif isinstance(part, str):
            out = f"{out}.{part}" if out else part
        else:
            out = f"{out}.{part}" if out else str(part)
    return out or "<root>"


def _get_value(payload: Any, loc: Tuple[Any, ...]) -> Any:
    cur = payload
    for part in loc:
        if isinstance(cur, dict):
            if part in cur:
                cur = cur[part]
            elif isinstance(part, str):
                # Union branch tags are not present in the payload.
                continue
            else:
                return None
        elif isinstance(cur, (list, tuple)):
            if isinstance(part, int):
                if 0 <= part < len(cur):
                    cur = cur[part]
                else:
                    return None
            elif isinstance(part, str):
                # Union branch tags are not present in the payload.
                continue
            else:
                return None
        else:
            return None
    return cur


def _warn(operation: str, errors: List[Dict[str, Any]], payload: Any) -> None:
    lines: List[str] = []
    for error in errors[:10]:
        loc = tuple(error.get("loc", ()))
        ctx = error.get("ctx") or {}
        if "expected" in ctx:
            expected = str(ctx["expected"])
        else:
            expected = error.get("msg") or error.get("type", "unknown")
        actual = type(_get_value(payload, loc)).__name__
        lines.append(f"{_fmt_loc(loc)}: expected {expected}, got {actual}")
    remaining = len(errors) - len(lines)
    if remaining > 0:
        lines.append(f"... and {remaining} more error(s)")
    detail = "; ".join(lines)
    warnings.warn(
        f"Tolerant response parsing used for operation {operation!r}: {detail}",
        UserWarning,
        stacklevel=3,
    )


def _union_origins() -> Tuple[Any, ...]:
    return (Union, types.UnionType)


def _is_union(tp: Any) -> bool:
    return typing.get_origin(tp) in _union_origins()


def _is_union_origin(origin: Any) -> bool:
    return origin in _union_origins()


def _is_model(tp: Any) -> bool:
    try:
        return isinstance(tp, type) and issubclass(tp, BaseModel)
    except TypeError:
        return False


def _is_container(tp: Any) -> bool:
    origin = typing.get_origin(tp)
    return origin in (
        dict,
        list,
        tuple,
        set,
        frozenset,
        collections.abc.Mapping,
        collections.abc.MutableMapping,
        collections.abc.Sequence,
        collections.abc.MutableSequence,
        collections.abc.Set,
        collections.abc.MutableSet,
        collections.deque,
    )


def _is_structured(tp: Any) -> bool:
    return _is_model(tp) or _is_container(tp)


def _types_namespace(tp: type) -> Dict[str, Any]:
    module_name = getattr(tp, "__module__", "") or ""
    package = module_name.rsplit(".", 1)[0] if "." in module_name else module_name
    namespace: Dict[str, Any] = {}
    for name, module in list(sys.modules.items()):
        if module is None:
            continue
        if name == module_name or name == package or name.startswith(package + "."):
            namespace.update(vars(module))
    module = sys.modules.get(module_name)
    if module is not None:
        namespace.update(vars(module))
    namespace[tp.__name__] = tp
    return namespace


def _rebuild(model: type) -> None:
    try:
        model.model_rebuild(force=True, raise_errors=False, _types_namespace=_types_namespace(model))
    except Exception:
        pass


def _model_alias_map(tp: type) -> Dict[str, str]:
    result: Dict[str, str] = {}
    for name, field in tp.model_fields.items():
        result[name] = name
        alias = getattr(field, "alias", None)
        if isinstance(alias, str):
            result.setdefault(alias, name)  # type: ignore[arg-type]
        validation_alias = getattr(field, "validation_alias", None)
        if isinstance(validation_alias, str):
            result.setdefault(validation_alias, name)
    return result


def _child_value(container: Any, key: Any) -> Any:
    if isinstance(container, dict):
        return container.get(key, _MISSING)
    if isinstance(container, (list, tuple)) and isinstance(key, int):
        if 0 <= key < len(container):
            return container[key]
    return _MISSING


def _branch_label(tp: Any) -> Optional[str]:
    if tp is type(None):
        return "NoneType"
    if _is_model(tp):
        return tp.__name__
    origin = typing.get_origin(tp)
    if origin is not None:
        if origin in (list, collections.abc.Sequence, collections.abc.MutableSequence):
            return "list"
        if origin in (dict, collections.abc.Mapping, collections.abc.MutableMapping):
            return "dict"
        if origin is tuple:
            return "tuple"
        if origin in (set, frozenset, collections.abc.Set, collections.abc.MutableSet):
            return "set"
        return None
    return getattr(tp, "__name__", None)


def _branch_score(branch: Any, value: Any, errors: List[Dict[str, Any]]) -> Tuple[int, int]:
    overlap = 0
    if _is_model(branch) and isinstance(value, dict):
        overlap = len(set(_model_alias_map(branch)) & set(value.keys()))
    if value is _MISSING:
        return (len(errors), -overlap)
    try:
        _cached_adapter(branch).validate_python(value)
        return (-1, -overlap)
    except ValidationError as exc:
        return (len(exc.errors()), -overlap)
    except Exception:
        return (10**6, -overlap)


def _rewrite_union(
    tp: Any,
    errors: List[Dict[str, Any]],
    value: Any,
    used: List[Dict[str, Any]],
) -> Any:
    args = list(typing.get_args(tp))
    labels: Dict[str, Any] = {}
    for arg in args:
        label = _branch_label(arg)
        if label is not None:
            labels.setdefault(label, arg)

    labeled: Dict[str, List[Dict[str, Any]]] = {}
    unlabeled: List[Dict[str, Any]] = []
    for error in errors:
        loc = tuple(error.get("loc", ()))
        if loc and loc[0] in labels:
            labeled.setdefault(loc[0], []).append(_strip_error(error))
        else:
            unlabeled.append(error)

    if labeled:
        if any(not _is_type_error(error) for error in unlabeled):
            return _HARD
        viable = [
            label
            for label, branch_errors in labeled.items()
            if all(_is_type_error(error) for error in branch_errors)
        ]
        if not viable:
            return _HARD
        if len(viable) == 1:
            best_label = viable[0]
            branch_errors = labeled[best_label]
        else:
            scored = sorted(
                viable,
                key=lambda label: (_branch_score(labels[label], value, labeled[label]), label),
            )
            best_label = scored[0]
            best_score = _branch_score(labels[best_label], value, labeled[best_label])
            second_score = _branch_score(labels[scored[1]], value, labeled[scored[1]])
            if (
                best_score == second_score
                and not _is_structured(labels[best_label])
                and not _is_structured(labels[scored[1]])
            ):
                for error in errors:
                    _mark_used(used, error)
                return Any
            branch_errors = labeled[best_label]
        chosen = labels[best_label]
    else:
        if any(not _is_type_error(error) for error in errors):
            return _HARD
        non_none = [arg for arg in args if arg is not type(None)]
        if not non_none:
            return _HARD
        if value is _MISSING or value is None:
            if len(non_none) != 1:
                return _HARD
            chosen = non_none[0]
            branch_errors = list(errors)
        else:
            scored_args = sorted(
                non_none,
                key=lambda arg: (_branch_score(arg, value, errors), non_none.index(arg)),
            )
            chosen = scored_args[0]
            best_score = _branch_score(chosen, value, errors)
            if len(scored_args) > 1:
                second_score = _branch_score(scored_args[1], value, errors)
                if (
                    best_score == second_score
                    and not _is_structured(chosen)
                    and not _is_structured(scored_args[1])
                ):
                    for error in errors:
                        _mark_used(used, error)
                    return Any
            branch_errors = list(errors)

    new_branch = _rewrite(chosen, branch_errors, value, used)
    if new_branch is _HARD:
        return _HARD
    if new_branch is chosen:
        return _HARD

    new_args: List[Any] = []
    replaced = False
    for arg in args:
        if arg is chosen and not replaced:
            new_args.append(new_branch)
            replaced = True
        else:
            new_args.append(arg)
    if not replaced:
        return _HARD
    if len(new_args) == 1:
        return new_args[0]
    try:
        return Union[tuple(new_args)]  # type: ignore[valid-type]
    except Exception:
        return _HARD


def _rewrite_model(
    tp: type,
    errors: List[Dict[str, Any]],
    value: Any,
    used: List[Dict[str, Any]],
) -> Any:
    global _dynamic_counter
    if issubclass(tp, RootModel) and "root" in tp.model_fields:
        field = tp.model_fields["root"]
        new_root = _rewrite(field.annotation, [dict(e) for e in errors], value, used)
        if new_root is _HARD:
            return _HARD
        if new_root is field.annotation:
            return tp
        try:
            signature = (tp, new_root)
            cache_key: Any = signature
            cached = _dynamic_cache.get(cache_key)
        except TypeError:
            cache_key = None
            cached = None
        if cached is not None:
            return cached
        _dynamic_counter += 1
        name = f"{tp.__name__}Tolerant{_dynamic_counter}"
        try:
            model = create_model(
                name, __base__=tp, __module__=tp.__module__, root=(new_root, copy.copy(field))
            )
        except Exception:
            return _HARD
        _rebuild(model)
        if not getattr(model, "__pydantic_complete__", True):
            return _HARD
        if cache_key is not None:
            try:
                _dynamic_cache[cache_key] = model
            except TypeError:
                pass
        return model

    aliases = _model_alias_map(tp)
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    first_keys: Dict[str, Any] = {}
    for error in errors:
        loc = tuple(error.get("loc", ()))
        if not loc:
            return _HARD
        first = loc[0]
        name = aliases.get(first, first)
        if name not in tp.model_fields:
            return _HARD
        first_keys.setdefault(name, first)
        child = _strip_error(error)
        grouped.setdefault(name, []).append(child)

    overrides: Dict[str, Any] = {}
    for name, child_errors in grouped.items():
        field = tp.model_fields[name]
        child_value = _child_value(value, first_keys.get(name, name))
        new_type = _rewrite(field.annotation, child_errors, child_value, used)
        if new_type is _HARD:
            return _HARD
        overrides[name] = (new_type, copy.copy(field))

    if not overrides:
        return tp

    try:
        signature = tuple(sorted((n, v[0]) for n, v in overrides.items()))
        cache_key = (tp, signature)
        cached = _dynamic_cache.get(cache_key)
    except TypeError:
        cache_key = None
        cached = None
    if cached is not None:
        return cached

    _dynamic_counter += 1
    name = f"{tp.__name__}Tolerant{_dynamic_counter}"
    try:
        model = create_model(name, __base__=tp, __module__=tp.__module__, **overrides)
    except Exception:
        return _HARD
    _rebuild(model)
    if not getattr(model, "__pydantic_complete__", True):
        return _HARD
    if cache_key is not None:
        try:
            _dynamic_cache[cache_key] = model
        except TypeError:
            pass
    return model


def _rewrite_dict(
    tp: Any, errors: List[Dict[str, Any]], value: Any, used: List[Dict[str, Any]]
) -> Any:
    args = typing.get_args(tp)
    key_type, value_type = (args + (Any, Any))[:2] if args else (Any, Any)
    value_errors: List[Dict[str, Any]] = []
    key_errors = False
    sample_value: Any = _MISSING
    for error in errors:
        loc = tuple(error.get("loc", ()))
        if not loc:
            return _HARD
        if len(loc) == 1:
            value_errors.append(_strip_error(error))
        else:
            second = loc[1]
            if second == "Key" or (isinstance(second, str) and second.startswith("[")):
                key_errors = True
            value_errors.append(_strip_error(error))
        if sample_value is _MISSING:
            sample_value = _child_value(value, loc[0])
    new_key = Any if key_errors else key_type
    new_value = (
        _rewrite(value_type, value_errors, sample_value, used) if value_errors else value_type
    )
    if new_value is _HARD:
        return _HARD
    origin = typing.get_origin(tp)
    try:
        return origin[new_key, new_value]  # type: ignore[index]
    except Exception:
        return Dict[new_key, new_value]  # type: ignore[valid-type]


def _rewrite_sequence(
    tp: Any, errors: List[Dict[str, Any]], value: Any, used: List[Dict[str, Any]]
) -> Any:
    args = typing.get_args(tp)
    origin = typing.get_origin(tp) or tp
    elem_type = args[0] if args else Any
    elem_errors: List[Dict[str, Any]] = []
    sample_value: Any = _MISSING
    for error in errors:
        loc = tuple(error.get("loc", ()))
        if not loc:
            return _HARD
        if sample_value is _MISSING:
            sample_value = _child_value(value, loc[0])
        elem_errors.append(_strip_error(error))
    new_elem = (
        _rewrite(elem_type, elem_errors, sample_value, used) if elem_errors else elem_type
    )
    if new_elem is _HARD:
        return _HARD
    if origin in (
        list,
        collections.abc.Sequence,
        collections.abc.MutableSequence,
    ):
        return List[new_elem]  # type: ignore[valid-type]
    try:
        return origin[new_elem]
    except Exception:
        return List[new_elem]  # type: ignore[valid-type]


def _rewrite_tuple(
    tp: Any, errors: List[Dict[str, Any]], value: Any, used: List[Dict[str, Any]]
) -> Any:
    args = typing.get_args(tp)
    if not args:
        return tp
    if len(args) == 2 and args[1] is Ellipsis:
        elem_errors = []
        sample_value: Any = _MISSING
        for error in errors:
            loc = tuple(error.get("loc", ()))
            if not loc:
                return _HARD
            if sample_value is _MISSING:
                sample_value = _child_value(value, loc[0])
            elem_errors.append(_strip_error(error))
        new_elem = (
            _rewrite(args[0], elem_errors, sample_value, used) if elem_errors else args[0]
        )
        if new_elem is _HARD:
            return _HARD
        return Tuple[new_elem, ...]  # type: ignore[valid-type]

    grouped: Dict[int, List[Dict[str, Any]]] = {}
    for error in errors:
        loc = tuple(error.get("loc", ()))
        if not loc:
            return _HARD
        index = loc[0]
        if not isinstance(index, int) or index >= len(args):
            return _HARD
        grouped.setdefault(index, []).append(_strip_error(error))
    new_args = list(args)
    for index, child_errors in grouped.items():
        rewritten = _rewrite(args[index], child_errors, _child_value(value, index), used)
        if rewritten is _HARD:
            return _HARD
        new_args[index] = rewritten
    try:
        return Tuple[tuple(new_args)]  # type: ignore[valid-type]
    except Exception:
        return _HARD


def _rewrite(
    tp: Any,
    errors: List[Dict[str, Any]],
    value: Any = _MISSING,
    used: Optional[List[Dict[str, Any]]] = None,
) -> Any:
    if used is None:
        used = []
    if not errors:
        return tp

    if _is_union(tp):
        return _rewrite_union(tp, errors, value, used)

    origin = typing.get_origin(tp)
    is_container = origin in (
        dict,
        collections.abc.Mapping,
        collections.abc.MutableMapping,
        tuple,
        list,
        collections.abc.Sequence,
        collections.abc.MutableSequence,
        set,
        frozenset,
        collections.abc.Set,
        collections.abc.MutableSet,
        collections.deque,
    )

    if _is_model(tp) or is_container:
        if any(not tuple(e.get("loc", ())) for e in errors):
            if any(not _is_type_error(error) for error in errors):
                return _HARD
            for error in errors:
                _mark_used(used, error)
            return Any
        if _is_model(tp):
            return _rewrite_model(tp, errors, value, used)
        if origin in (dict, collections.abc.Mapping, collections.abc.MutableMapping):
            return _rewrite_dict(tp, errors, value, used)
        if origin is tuple:
            return _rewrite_tuple(tp, errors, value, used)
        return _rewrite_sequence(tp, errors, value, used)

    if any(not _is_type_error(error) for error in errors):
        return _HARD
    for error in errors:
        _mark_used(used, error)
    return Any


def _root_is_relaxable(tp: Any) -> bool:
    if _is_model(tp):
        if issubclass(tp, RootModel) and "root" in tp.model_fields:
            return _root_is_relaxable(tp.model_fields["root"].annotation)
        return True
    origin = typing.get_origin(tp)
    if _is_union_origin(origin):
        return False
    return _is_container(tp)


def parse_response(response_type: Any, payload: Any, *, operation: str) -> Any:
    """Validate *payload* against *response_type*, tolerating field type errors.

    Valid payloads go through the normal Pydantic lax validation path and are
    returned unchanged.  When only nested field/container type mismatches
    occur, the offending leaves are widened to ``Any`` and the payload is
    validated again in full, so nested models and validators still run.
    Structural errors (missing/extra/root/custom) are re-raised unchanged.
    """

    adapter = _cached_adapter(response_type)
    try:
        return adapter.validate_python(payload)
    except ValidationError as exc:
        original = exc
        raw_errors = exc.errors()

    if any(not tuple(e.get("loc", ())) for e in raw_errors):
        raise original
    if any(e.get("type") == "extra_forbidden" for e in raw_errors):
        raise original
    if not _root_is_relaxable(response_type):
        raise original

    used: List[Dict[str, Any]] = []
    rewritten = _rewrite(response_type, [dict(e) for e in raw_errors], payload, used)
    if rewritten is response_type or rewritten is Any or rewritten is _HARD:
        raise original

    try:
        result = _cached_adapter(rewritten).validate_python(payload)
    except (ValidationError, PydanticUserError):
        raise original

    _warn(operation, used if used else [dict(e) for e in raw_errors], payload)
    return result
