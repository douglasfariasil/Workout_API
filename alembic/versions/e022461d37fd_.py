"""empty message

Revision ID: e022461d37fd
Revises: a3fdc2a1b0cc
Create Date: 2025-08-27 16:08:19.065082

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e022461d37fd'
down_revision: Union[str, Sequence[str], None] = 'a3fdc2a1b0cc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
