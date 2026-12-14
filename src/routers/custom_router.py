"""Кастомизированный HTTP API роутер."""

from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from fastapi import APIRouter
from fastapi.params import Depends


class CustomRouter:
    """
    Кастомизированный HTTP API роутер.
    """

    def __init__(
        self,
        router_prefix: str,
        name: str,
        description: str,
        has_authentication: bool = True,
        dependencies: Optional[List[Depends]] = None,
        deprecated: Optional[bool] = None,
        include_in_schema: bool = True,
        responses: Optional[Dict[Any, Dict[str, Any]]] = None,
    ):
        """
        :param router_prefix: Префикс путей роутера. Пример: /items.
        :param name: Название роутера на английском. Пример: Items.
        :param description: Описание роутера. Пример: Работа с объектами.
        :param has_authentication: Имеет ли роутер аутентификацию.
        :param dependencies: Список глобальных зависимостей роутера.
        :param deprecated: Роутер устарел.
        :param include_in_schema: Включить ли в схему.
        :param responses: Дополнительные ответы OpenAPI.
        """

        self._name = name
        self._description = description
        self._has_authentication = has_authentication
        self._deprecated = deprecated
        self._include_in_schema = include_in_schema

        if not dependencies:
            dependencies = list()
        self._api_router = APIRouter(
            prefix=router_prefix,
            dependencies=dependencies,
            deprecated=self._deprecated,
            include_in_schema=self._include_in_schema,
            responses=responses,
        )

    @property
    def name(self) -> str:
        return self._name

    @property
    def description(self) -> str:
        return self._description

    @property
    def has_authentication(self) -> bool:
        return self._has_authentication

    @property
    def api_router(self) -> APIRouter:
        return self._api_router

    def __str__(self) -> str:
        return f'{self._name} - {self._description}'

    def __repr__(self) -> str:
        return self.__str__()
