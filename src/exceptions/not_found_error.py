"""Ошибка отсутствия объекта."""

from http import HTTPStatus

from src.enums import MessageEnum
from .base_response_error import BaseResponseError


class NotFoundError(BaseResponseError):
    """
    Ошибка отсутствия объекта.
    """

    def __init__(self, message: str = MessageEnum.NOT_FOUND_ERROR_MESSAGE.value):
        super().__init__(
            message=message,
            code=HTTPStatus.NOT_FOUND,
        )
