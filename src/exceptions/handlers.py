"""Обработчики кастомных ошибок для FastAPI."""

from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError as PydanticValidationError

from src.builtin_types import CustomLogger
from src.enums import MessageEnum
from .base_response_error import BaseResponseError


def register_exception_handlers(app: FastAPI) -> None:
    """
    Регистрация обработчиков ошибок.

    :param app: Приложение FastAPI.
    :return: None.
    """

    @app.exception_handler(BaseResponseError)
    async def base_response_error_handler(request: Request, exc: BaseResponseError) -> JSONResponse:
        """
        Обработка ошибок ответов.

        :param request: Клиентский запрос.
        :param exc: Ошибка.
        :return: JSON-ответ с кодом и сообщением ошибки.
        """

        CustomLogger.error(f'{request.method} {request.url.path}: {exc.message}')

        from src.utils import JsonResponseMapper

        message = exc.message.value if isinstance(exc.message, MessageEnum) else str(exc.message)

        return await JsonResponseMapper.get_from_base_response_error(
            exception=exc,
            message=message,
        )

    @app.exception_handler(PydanticValidationError)
    async def pydantic_validation_error_handler(
        request: Request,
        exc: PydanticValidationError,
    ) -> JSONResponse:
        """
        Обработка ошибок валидации Pydantic.

        :param request: Клиентский запрос.
        :param exc: Ошибка валидации.
        :return: JSON-ответ с ошибкой.
        """

        from src.utils import JsonResponseMapper

        CustomLogger.error(f'{request.method} {request.url.path}: validation error')

        return await JsonResponseMapper.get_from_pydantic_validation_error(
            pydantic_validation_error=exc,
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        """
        Обработка необработанных исключений.

        :param request: Клиентский запрос.
        :param exc: Исключение.
        :return: JSON-ответ с ошибкой.
        """

        from src.utils import JsonResponseMapper

        CustomLogger.error(f'{request.method} {request.url.path}: {exc!r}')

        return await JsonResponseMapper.get_from_exception(exception=exc)
