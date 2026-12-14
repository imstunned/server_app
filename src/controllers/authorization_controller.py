"""Контроллер для авторизации пользователя."""

from typing import Tuple

from passlib.context import CryptContext

from src.builtin_types import CustomLogger
from src.exceptions import InvalidCredentialsError
from src.repositories import AccessTokenRepository
from src.repositories import RefreshTokenRepository
from src.repositories import UserRepository
from src.schemas.requests import LoginRequestSchema
from src.schemas.responses import TokensResponse
from src.utils import CommonUtils
from .tokens_controller import TokensController


class AuthorizationController(TokensController):
    """
    Контроллер для авторизации пользователя.
    """

    def __init__(
        self,
        user_repository: UserRepository,
        access_token_repository: AccessTokenRepository,
        refresh_token_repository: RefreshTokenRepository,
        password_context: CryptContext,
    ):
        super().__init__(
            user_repository=user_repository,
            refresh_token_repository=refresh_token_repository,
            access_token_repository=access_token_repository,
        )
        self._password_context = password_context

    async def login_user(self, login_request: LoginRequestSchema) -> Tuple[TokensResponse, str, str]:
        """
        Вход пользователя в приложение.

        :param login_request: Данные для входа пользователя.
        :return: Пара токенов, имя пользователя и e-mail.
        :raise InvalidCredentialsError: Если логин или пароль неверны.
        """

        user_dto = await self._user_repository.get_user_by_login(login=login_request.login)

        if user_dto:
            is_valid_password = CommonUtils.verify_password(
                plain_password=login_request.password,
                hashed_password=user_dto.password,
                password_context=self._password_context,
            )

            if is_valid_password:
                CustomLogger.info(f'User {user_dto.id} logged in')
                tokens_response = await self.create_tokens(user_id=user_dto.id)  # type: ignore[arg-type]

                return tokens_response, user_dto.username, user_dto.email

        CustomLogger.warning(f'Invalid credentials for login {login_request.login}')

        raise InvalidCredentialsError()
