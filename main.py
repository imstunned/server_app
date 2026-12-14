"""Лабораторные работы №5-7. Точка входа в приложение."""

from uvicorn import run

from settings import app_settings
from src.application import MountedApplication
from src.application import RootApplication
from src.builtin_types import CustomLogger
from src.enums import ApplicationEnum
from src.routers import admin_user_router
from src.routers import web_authentication_router
from src.routers import web_authorization_router
from src.routers import web_post_router
from src.routers import web_user_router

web_application = MountedApplication(
    swagger_title_prefix='Web',
    routers={
        0: [],
        1: [
            web_post_router,
            web_user_router,
            web_authorization_router,
            web_authentication_router,
        ],
        2: [],
    },
    application_id=ApplicationEnum.web.value,
    mount_path='/web',
)
admin_application = MountedApplication(
    swagger_title_prefix='Admin',
    routers={
        0: [],
        1: [
            admin_user_router,
        ],
        2: [],
    },
    application_id=ApplicationEnum.admin.value,
    mount_path='/admin',
)

main_application = RootApplication(
    mounted_applications=[
        admin_application,
        web_application,
    ]
)

application = main_application.create_app()
app = application


def main() -> None:
    """
    Запуск сервера.
    """

    try:
        CustomLogger.info('Start FastAPI application')
        run(
            app,
            host=app_settings.HOST,
            port=app_settings.PORT,
            log_config=CustomLogger.LOGGING_CONFIG,
        )
    except Exception as exc:
        CustomLogger.error(f'FastAPI start failed: {exc}')


if __name__ == '__main__':
    main()
