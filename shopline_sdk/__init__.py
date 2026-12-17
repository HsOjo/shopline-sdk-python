"""
Shopline SDK for Python

A Python SDK for interacting with the Shopline OpenAPI.
"""

__author__ = "Shopline"
__description__ = "Shopline OpenAPI on python implement. (From https://open-api.docs.shoplineapp.com)"

from . import exceptions
from . import models
from . import apis
from .client import ShoplineAPIClient
from .exceptions import *
from .response_validation import parse_response


def _rebuild_model_forward_refs() -> None:
    """以全部模型类为共享命名空间重建嵌套模型，解析悬空的跨模块 forward ref。

    生成的模型文件将跨模块 import 放在 ``if TYPE_CHECKING`` 下，运行时命名空间
    缺少被引用名称，嵌套模型的 forward ref 保持未解析，导致
    ``model_json_schema()`` 抛 PydanticUserError（not fully defined）。
    """
    from importlib import import_module
    from pkgutil import iter_modules
    from pydantic import BaseModel

    package = import_module(__name__ + ".models")
    shared_namespace: dict[str, type] = {}
    model_classes: list[type[BaseModel]] = []
    for module_info in iter_modules(package.__path__):
        module = import_module(f"{package.__name__}.{module_info.name}")
        for name in dir(module):
            obj = getattr(module, name)
            if (
                isinstance(obj, type)
                and issubclass(obj, BaseModel)
                and obj.__module__ == module.__name__
            ):
                shared_namespace[name] = obj
                model_classes.append(obj)
    for model_class in model_classes:
        module = import_module(model_class.__module__)
        model_class.model_rebuild(
            _types_namespace={**module.__dict__, **shared_namespace}
        )


_rebuild_model_forward_refs()

__all__ = [
    "parse_response",
    "ShoplineAPIClient",
]
