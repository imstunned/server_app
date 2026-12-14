"""Настройки приложения."""

from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class AppSettings(BaseSettings):
    """
    Настройки приложения.
    """

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
    )

    # Приложение
    APP: str = 'main:app'
    HOST: str = '0.0.0.0'
    PORT: int = 8000
    SWAGGER_TITLE: str = 'Blog API'
    APP_VERSION: str = '1.0.0'
    ROOT_PATH: str = ''
    IS_DEBUG: bool = False
    STATIC_PATH: str = 'src/static'
    AUTH_URL: str = 'http://127.0.0.1:8000'

    # База данных
    SQL_DSN: str = 'postgresql+asyncpg://postgres:qwerty@localhost:5432/blog_api'
    POSTGRES_USER: str = 'postgres'
    POSTGRES_PASSWORD: str = 'qwerty'
    POSTGRES_HOST: str = 'localhost'
    POSTGRES_DB: str = 'blog_api'
    USERS_SQL_SCHEMA: str = 'users'
    POSTS_SQL_SCHEMA: str = 'post'

    # JWT
    SECRET_KEY: str = 'change-me-in-production'
    JWT_ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRES_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRES_MINUTES: int = 60 * 24 * 30
    APPLICATION_ID: int = 1

    # SMTP
    SMTP_HOST: str = 'example.mail.com'
    SMTP_PORT: int = 587
    SMTP_USER: str = 'example@gmail.com'
    SMTP_PASSWORD: str = 'change-me-app-password'
    SMTP_TIMEOUT: int = 10
    SMTP_USE_TLS: bool = False
    SMTP_START_TLS: bool = True
    SMTP_ALLOWED_SENDER_DOMAINS: str = 'example.com'
    IS_NEED_SEND_EMAIL: bool = False


app_settings = AppSettings()
