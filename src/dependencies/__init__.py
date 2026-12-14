"""Зависимости FastAPI."""

from .common_dependencies import get_password_context
from .common_dependencies import sqlalchemy_async_session_generator
from .common_factories import async_smtp_session_factory
from .common_factories import get_aiosmtplib_session_generator
from .controllers_dependencies import get_authentication_controller
from .controllers_dependencies import get_authorization_controller
from .controllers_dependencies import get_post_controller
from .controllers_dependencies import get_tokens_controller
from .controllers_dependencies import get_user_controller
from .controllers_factories import smtp_controller_factory
from .decorator_dependencies import add_smtp_controller
from .repositories_dependencies import get_access_token_repository
from .repositories_dependencies import get_post_repository
from .repositories_dependencies import get_refresh_token_repository
from .repositories_dependencies import get_user_repository
from .repositories_factories import smtp_repository_factory
from .repositories_factories import static_files_repository_factory

__all__ = [
    'add_smtp_controller',
    'async_smtp_session_factory',
    'get_access_token_repository',
    'get_aiosmtplib_session_generator',
    'get_authentication_controller',
    'get_authorization_controller',
    'get_password_context',
    'get_post_controller',
    'get_post_repository',
    'get_refresh_token_repository',
    'get_tokens_controller',
    'get_user_controller',
    'get_user_repository',
    'smtp_controller_factory',
    'smtp_repository_factory',
    'sqlalchemy_async_session_generator',
    'static_files_repository_factory',
]
