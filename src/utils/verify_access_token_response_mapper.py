"""Маппер ответа на проверку access-токена."""

from typing import Optional

from aiohttp import ClientResponse

from src.builtin_types import Session
from src.schemas.responses import SessionResponse
from src.schemas.responses import VerifyAccessTokenResponse


class VerifyAccessTokenResponseMapper:
    """
    Сборка ответа на проверку access-токена.
    """

    @staticmethod
    def map_verify_access_token_response(
        access_token: str,
        session: Optional[Session] = None,
    ) -> VerifyAccessTokenResponse:
        """
        Сборка схемы ответа на проверку access-токена.

        :param access_token: access-токен.
        :param session: Сессия внешнего запроса.
        :return: Ответ на проверку access-токена.
        """

        session_response = None
        if session is not None:
            session_response = SessionResponse(
                request_id=session.request_id,
                application_id=session.application_id,
                user_id=session.user_id,
            )

        return VerifyAccessTokenResponse(
            access_token=access_token,
            session=session_response,
        )

    @staticmethod
    async def map_from_http_response(response: ClientResponse) -> VerifyAccessTokenResponse:
        """
        Сборка схемы ответа на проверку access-токена из HTTP-ответа.

        :param response: HTTP-ответ.
        :return: Ответ на проверку access-токена.
        """

        data = await response.json()

        return VerifyAccessTokenResponse.model_validate(obj=data)
