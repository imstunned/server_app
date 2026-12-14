"""Мапперы (сборка DTO)."""

from src.schemas.data_transfer_objects import PostCreateDto
from src.schemas.data_transfer_objects import PostFullDto


class PostFullDtoMapper:
    """
    Сборка полного DTO поста.
    """

    @staticmethod
    def map_from_create_dto(post_create_dto: PostCreateDto, user_id: int) -> PostFullDto:
        """
        Сборка полного DTO поста из DTO создания и ID пользователя.

        :param post_create_dto: DTO создания поста.
        :param user_id: ID пользователя, создающего пост.
        :return: Полный DTO поста.
        """

        return PostFullDto(
            user_id=user_id,
            name=post_create_dto.name,
            content=post_create_dto.content,
        )
