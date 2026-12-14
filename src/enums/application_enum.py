"""Перечисление идентификаторов приложений."""

from enum import Enum


class ApplicationEnum(int, Enum):
    """
    Перечисление идентификаторов приложений.
    """

    web = 1
    admin = 2
