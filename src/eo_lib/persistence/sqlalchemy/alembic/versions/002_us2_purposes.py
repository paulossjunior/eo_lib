"""US2 team purposes.

Revision ID: 002_us2_purposes
Revises: 001_us1_initial
Create Date: 2025-12-28

"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "002_us2_purposes"
down_revision = "001_us1_initial"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "team_purposes",
        sa.Column(
            "team_id",
            sa.String(),
            sa.ForeignKey("teams.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("statement", sa.String(), nullable=False),
    )
    op.create_index("ix_team_purposes_team_id", "team_purposes", ["team_id"])


def downgrade() -> None:
    op.drop_index("ix_team_purposes_team_id", table_name="team_purposes")
    op.drop_table("team_purposes")
