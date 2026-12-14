"""rename post author_id to user_id

Revision ID: 8f3a1c2d4e5b
Revises: f92353c2dbda
Create Date: 2026-12-14 18:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8f3a1c2d4e5b'
down_revision: Union[str, Sequence[str], None] = 'f92353c2dbda'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column(
        'post',
        'author_id',
        new_column_name='user_id',
        schema='post',
        existing_type=sa.Integer(),
        existing_nullable=False,
        existing_comment='ID автора поста',
        comment='ID пользователя, создавшего пост',
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column(
        'post',
        'user_id',
        new_column_name='author_id',
        schema='post',
        existing_type=sa.Integer(),
        existing_nullable=False,
        existing_comment='ID пользователя, создавшего пост',
        comment='ID автора поста',
    )
