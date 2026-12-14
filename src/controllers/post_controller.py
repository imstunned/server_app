"""Контроллер для работы с постами."""

from datetime import datetime
from typing import List
from typing import Optional

from src.builtin_types import CustomLogger
from src.interfaces.controllers import BaseControllerInterface
from src.repositories import PostRepository
from src.schemas.data_transfer_objects import PostCreateDto
from src.schemas.data_transfer_objects import PostFullDto
from src.schemas.data_transfer_objects import PostShortDto
from src.schemas.data_transfer_objects import PostUpdateDto
from src.utils import PostFullDtoMapper


class PostController(BaseControllerInterface):
    """
    Контроллер для работы с постами.
    """

    def __init__(self, post_repository: PostRepository):
        self._post_repository = post_repository

    async def get_post_by_id(self, post_id: int) -> Optional[PostFullDto]:
        """
        Получение поста по ID.

        :param post_id: ID поста.
        :return: Полный DTO поста.
        """

        return await self._post_repository.get_one_full_by_id(object_id=post_id)

    async def get_post_many(self) -> List[PostShortDto]:
        """
        Получение списка постов.

        :return: Список кратких DTO постов.
        """

        return await self._post_repository.get_many_short()

    async def get_posts_by_user(
        self,
        user_id: int,
        limit: int = 10,
        offset: int = 0,
        created_from: Optional[datetime] = None,
        created_to: Optional[datetime] = None,
    ) -> List[PostShortDto]:
        """
        Получение постов пользователя с пагинацией и фильтром по дате создания.

        :param user_id: ID пользователя.
        :param limit: Максимальное количество постов.
        :param offset: Смещение выборки.
        :param created_from: Нижняя граница даты создания.
        :param created_to: Верхняя граница даты создания.
        :return: Список кратких DTO постов.
        """

        return await self._post_repository.get_many_short_by_user(
            user_id=user_id,
            limit=limit,
            offset=offset,
            created_from=created_from,
            created_to=created_to,
        )

    async def create_post(self, post_create_dto: PostCreateDto, user_id: int) -> PostFullDto:
        """
        Создание поста.

        :param post_create_dto: DTO нового поста.
        :param user_id: ID пользователя, создающего пост.
        :return: Полный DTO созданного поста.
        """

        CustomLogger.info(f'Create post for user {user_id}')
        post_full_dto = PostFullDtoMapper.map_from_create_dto(
            post_create_dto=post_create_dto,
            user_id=user_id,
        )

        return await self._post_repository.upsert(dto=post_full_dto)

    async def update_post(self, post_id: int, post_update_dto: PostUpdateDto) -> Optional[PostFullDto]:
        """
        Обновление поста.

        :param post_id: ID поста.
        :param post_update_dto: DTO с изменяемыми полями.
        :return: Полный DTO обновлённого поста.
        """

        post_full_dto = await self._post_repository.get_one_full_by_id(object_id=post_id)

        if post_full_dto is None:
            return None

        post_full_dto = post_full_dto.model_copy(
            update=post_update_dto.model_dump(exclude_none=True),
        )

        return await self._post_repository.upsert(dto=post_full_dto)

    async def delete_post(self, post_id: int) -> bool:
        """
        Удаление поста.

        :param post_id: ID поста.
        :return: Признак успешного удаления.
        """

        return await self._post_repository.delete_one_by_id(object_id=post_id)
