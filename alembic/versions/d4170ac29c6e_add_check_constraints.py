"""add check constraints

Revision ID: d4170ac29c6e
Revises: 119f0aaa49a5
Create Date: 2026-04-26 14:47:18.825297

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd4170ac29c6e'
down_revision = '119f0aaa49a5'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("donation") as batch_op:
        batch_op.alter_column(
            "user_id",
            existing_type=sa.Integer(),
            nullable=False
        )


def downgrade():
    with op.batch_alter_table("donation") as batch_op:
        batch_op.alter_column(
            "user_id",
            existing_type=sa.Integer(),
            nullable=True
        )
