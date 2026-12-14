"""Репозиторий для работы с постами."""

from datetime import datetime
from typing import List
from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import PostModel
from src.schemas.data_transfer_objects import PostFullDto
from src.schemas.data_transfer_objects import PostShortDto
from .base_db_repository import BaseDbRepository


class PostRepository(BaseDbRepository[PostModel, PostFullDto, PostShortDto]):
    """
    Репозиторий для работы с постами.
    """

    def __init__(
        self,
        async_db_session: AsyncSession,
    ):
        super().__init__(
            async_db_session=async_db_session,
            model_type=PostModel,
            full_schema_type=PostFullDto,
            short_schema_type=PostShortDto,
        )

    async def get_many_short_by_user(
        self,
        user_id: int,
        limit: int = 10,
        offset: int = 0,
        created_from: Optional[datetime] = None,
        created_to: Optional[datetime] = None,
    ) -> List[PostShortDto]:
        """
        Получение списка постов пользователя с пагинацией и фильтром по дате.

        :param user_id: ID пользователя.
        :param limit: Максимальное количество постов.
        :param offset: Смещение выборки.
        :param created_from: Нижняя граница даты создания.
        :param created_to: Верхняя граница даты создания.
        :return: Список кратких DTO постов.
        """

        statement = select(self.model_type).where(self.model_type.user_id == user_id)

        if created_from is not None:
            statement = statement.where(self.model_type.created_at >= created_from)
        if created_to is not None:
            statement = statement.where(self.model_type.created_at <= created_to)

        statement = (
            statement
            .order_by(self.model_type.created_at.desc(), self.model_type.id.desc())
            .offset(offset)
            .limit(limit)
        )
        result = await self._async_db_session.execute(statement)

        return [
            self._short_schema_type.model_validate(obj=model)
            for model in result.scalars().all()
        ]
