"""Маппер JSON-ответов об ошибках."""

from typing import Any
from typing import Dict

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import ValidationError as PydanticValidationError

from src.builtin_types import CustomLogger
from src.enums import MessageEnum
from src.exceptions import BaseResponseError
from src.exceptions import ValidationError


class JsonResponseMapper:
    """
    Сборка JSON-ответов для обработчиков исключений.
    """

    @staticmethod
    async def get_from_base_response_error(
        exception: BaseResponseError,
        message: str,
    ) -> JSONResponse:
        """
        Ответ для кастомной ошибки приложения.

        :param exception: Ошибка приложения.
        :param message: Текст сообщения.
        :return: JSON-ответ.
        """

        content: Dict[str, Any] = {'message': message}
        if isinstance(exception, ValidationError):
            content['data'] = jsonable_encoder(exception.data)

        return JSONResponse(
            status_code=int(exception.code),
            content=content,
        )

    @staticmethod
    async def get_from_pydantic_validation_error(
        pydantic_validation_error: PydanticValidationError,
    ) -> JSONResponse:
        """
        Ответ для ошибки валидации Pydantic.

        :param pydantic_validation_error: Ошибка валидации Pydantic.
        :return: JSON-ответ.
        """

        return JSONResponse(
            status_code=422,
            content={
                'message': MessageEnum.VALIDATION_ERROR_MESSAGE.value,
                'errors': jsonable_encoder(pydantic_validation_error.errors(include_url=False)),
            },
        )

    @staticmethod
    async def get_from_exception(exception: Exception) -> JSONResponse:
        """
        Ответ для необработанного исключения.

        :param exception: Исключение.
        :return: JSON-ответ.
        """

        CustomLogger.error(f'Unhandled exception: {exception!r}')

        return JSONResponse(
            status_code=500,
            content={'message': MessageEnum.INTERNAL_SERVER_ERROR_MESSAGE.value},
        )
