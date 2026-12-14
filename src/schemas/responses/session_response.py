"""Ответ с информацией о сессии."""

from pydantic import Field

from src.schemas.common import BaseSchema


class SessionResponse(BaseSchema):
    """
    Информация о сессии внешнего запроса.
    """

    request_id: str = Field(
        description='Идентификатор запроса',
        kw_only=True,
    )
    application_id: int = Field(
        description='Идентификатор приложения',
        ge=1,
        kw_only=True,
    )
    user_id: int = Field(
        description='Идентификатор пользователя',
        ge=1,
        kw_only=True,
    )
