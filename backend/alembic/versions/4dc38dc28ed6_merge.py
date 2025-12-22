"""merge

Revision ID: 4dc38dc28ed6
Revises: 75765344b251, 363d68c1b3de
Create Date: 2025-12-09 20:38:54.745906

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4dc38dc28ed6'
down_revision: Union[str, None] = ('75765344b251', '363d68c1b3de')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
