"""US3 projects and team context.

Revision ID: 003_us3_project_org
Revises: 002_us2_purposes
Create Date: 2025-12-28

"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa


revision = "003_us3_project_org"
down_revision = "002_us2_purposes"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "projects",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
    )

    op.add_column("teams", sa.Column("project_id", sa.String(), nullable=True))
    op.create_foreign_key(
        "fk_teams_project_id_projects",
        "teams",
        "projects",
        ["project_id"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_index("ix_teams_project_id", "teams", ["project_id"])


def downgrade() -> None:
    op.drop_index("ix_teams_project_id", table_name="teams")
    op.drop_constraint("fk_teams_project_id_projects", "teams", type_="foreignkey")
    op.drop_column("teams", "project_id")

    op.drop_table("projects")
