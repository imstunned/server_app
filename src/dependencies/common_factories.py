"""Фабрики зависимостей."""

from typing import AsyncGenerator
from typing import Callable

from aiosmtplib import SMTP
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import async_sessionmaker

from src.builtin_types import CustomLogger


def get_sqlalchemy_async_session_generator(
    async_session_maker: async_sessionmaker[AsyncSession],
) -> Callable[[], AsyncGenerator[AsyncSession, None]]:
    """
    Фабрика генератора асинхронных сессий БД.

    :param async_session_maker: Фабрика сессий.
    :return: Генератор асинхронных сессий.
    """

    async def sqlalchemy_async_session_generator() -> AsyncGenerator[AsyncSession, None]:
        """
        Генератор асинхронных сессий БД.

        :return: AsyncSession.
        """

        async_session = async_session_maker()

        try:
            yield async_session

            await async_session.commit()
        except SQLAlchemyError:
            await async_session.rollback()
            await async_session.close()

            raise
        else:
            await async_session.close()

    return sqlalchemy_async_session_generator


def get_aiosmtplib_session_generator(
    hostname: str,
    port: int,
    username: str,
    password: str,
    timeout: int,
    use_tls: bool = False,
    start_tls: bool = False,
) -> Callable[[], AsyncGenerator[SMTP, None]]:
    """
    Создание генератора асинхронной SMTP сессии.

    :param timeout: Таймаут подключения к SMTP (в секундах).
    :param hostname: Хост SMTP сервера.
    :param port: Порт SMTP сервера.
    :param username: Имя для подключения к SMTP.
    :param password: Пароль для подключения к SMTP.
    :param use_tls: Подключение к SMTP серверу через TLS/SSL.
    :param start_tls: Флаг для инициализации STARTTLS при подключении.
    :return: Генератор SMTP-сессий.
    """

    async def aiosmtplib_session_generator() -> AsyncGenerator[SMTP, None]:
        """
        Генератор асинхронной сессии SMTP.

        :yield: Асинхронная сессия SMTP.
        """

        CustomLogger.info('Get aiosmtplib session')

        async_smtp_client = SMTP(
            hostname=hostname,
            port=port,
            username=username,
            password=password,
            use_tls=use_tls,
            start_tls=start_tls,
            timeout=timeout,
        )

        try:
            await async_smtp_client.connect()
            CustomLogger.info(f'Success connection {async_smtp_client}')

            yield async_smtp_client
        except Exception as exc:
            CustomLogger.error(f'Exception aiosmtplib session: {exc}')
        finally:
            CustomLogger.info('Close aiosmtplib session')

            if async_smtp_client.is_connected:
                await async_smtp_client.quit()

    return aiosmtplib_session_generator


def async_smtp_session_factory(
    hostname: str,
    port: int,
    username: str,
    password: str,
    timeout: int,
    use_tls: bool = False,
    start_tls: bool = False,
) -> SMTP:
    """
    Фабрика для создания асинхронной сессии SMTP.

    :param timeout: Таймаут подключения к SMTP (в секундах).
    :param hostname: Хост SMTP сервера.
    :param port: Порт SMTP сервера.
    :param username: Имя для подключения к SMTP.
    :param password: Пароль для подключения к SMTP.
    :param use_tls: Подключение к SMTP серверу через TLS/SSL.
    :param start_tls: Флаг для инициализации STARTTLS при подключении.
    :return: Асинхронная SMTP сессия.
    """

    CustomLogger.info('Get async smtp session')

    async_smtp_session = SMTP(
        hostname=hostname,
        port=port,
        username=username,
        password=password,
        timeout=timeout,
        use_tls=use_tls,
        start_tls=start_tls,
    )

    return async_smtp_session
