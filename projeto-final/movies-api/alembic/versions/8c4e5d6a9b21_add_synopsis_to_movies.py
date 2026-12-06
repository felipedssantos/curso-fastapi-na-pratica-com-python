"""add synopsis to movies

Revision ID: 8c4e5d6a9b21
Revises: 3f9a1c2b7d10
Create Date: 2026-10-23 10:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# identificadores da revisão, usados pelo Alembic.
revision: str = "8c4e5d6a9b21"
down_revision: Union[str, None] = "3f9a1c2b7d10"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Altera a tabela movies (no SQLite, o Alembic recria a tabela).
    with op.batch_alter_table("movies", schema=None) as batch_op:
        batch_op.add_column(sa.Column("synopsis", sa.String(length=1000), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("movies", schema=None) as batch_op:
        batch_op.drop_column("synopsis")
