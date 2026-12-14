"""Менеджер текущей сессии запроса."""

from src.builtin_types import Session
from src.builtin_types import external_request_session


class SessionManager:
    """
    Утилиты для работы с текущей сессией запроса.
    """

    @classmethod
    def get_session(cls) -> Session:
        """
        Получение текущей сессии.

        :return: Сессия текущего запроса.
        """

        return external_request_session.get()

    @classmethod
    def get_user_id(cls) -> int:
        """
        Получение идентификатора текущего пользователя.

        :return: Идентификатор пользователя.
        """

        return external_request_session.get().user_id

    @classmethod
    def update_user_id(cls, user_id: int) -> None:
        """
        Установка идентификатора пользователя в текущей сессии.

        :param user_id: Идентификатор пользователя.
        :return: None.
        """

        external_request_session.get().user_id = user_id

    @classmethod
    def update_application_id(cls, application_id: int) -> None:
        """
        Установка идентификатора приложения в текущей сессии.

        :param application_id: Идентификатор приложения.
        :return: None.
        """

        external_request_session.get().application_id = application_id
