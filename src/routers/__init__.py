"""Роутеры приложения."""

from .admin_user_router import admin_user_router
from .authentication_router import authentication_router
from .authentication_router import web_authentication_router
from .authorization_router import authorization_router
from .authorization_router import web_authorization_router
from .custom_router import CustomRouter
from .post_router import post_router
from .post_router import web_post_router
from .user_router import user_router
from .user_router import web_user_router

__all__ = [
    'CustomRouter',
    'admin_user_router',
    'authentication_router',
    'authorization_router',
    'post_router',
    'user_router',
    'web_authentication_router',
    'web_authorization_router',
    'web_post_router',
    'web_user_router',
]
