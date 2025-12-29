from __future__ import annotations

from sqlalchemy import ForeignKey, ForeignKeyConstraint, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class OrganizationORM(Base):
    __tablename__ = "organizations"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)

    roles: Mapped[list["RoleORM"]] = relationship(
        back_populates="organization",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    teams: Mapped[list["TeamORM"]] = relationship(
        back_populates="organization",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class PersonORM(Base):
    __tablename__ = "people"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)


class ProjectORM(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)

    teams: Mapped[list["TeamORM"]] = relationship(back_populates="project")


class RoleORM(Base):
    __tablename__ = "roles"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    organization_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name: Mapped[str] = mapped_column(String, nullable=False)

    organization: Mapped[OrganizationORM] = relationship(back_populates="roles")


class TeamORM(Base):
    __tablename__ = "teams"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    organization_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    project_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("projects.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(String, nullable=False)

    organization: Mapped[OrganizationORM] = relationship(back_populates="teams")
    project: Mapped[ProjectORM | None] = relationship(back_populates="teams")
    memberships: Mapped[list["TeamMembershipORM"]] = relationship(
        back_populates="team",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    purposes: Mapped[list["TeamPurposeORM"]] = relationship(
        back_populates="team",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class TeamPurposeORM(Base):
    __tablename__ = "team_purposes"

    team_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("teams.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    )
    id: Mapped[str] = mapped_column(String, primary_key=True)
    statement: Mapped[str] = mapped_column(String, nullable=False)

    team: Mapped[TeamORM] = relationship(back_populates="purposes")


class TeamMembershipORM(Base):
    __tablename__ = "team_memberships"

    team_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("teams.id", ondelete="CASCADE"),
        primary_key=True,
    )
    person_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("people.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    )

    team: Mapped[TeamORM] = relationship(back_populates="memberships")
    role_links: Mapped[list["MembershipRoleORM"]] = relationship(
        back_populates="membership",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class MembershipRoleORM(Base):
    __tablename__ = "membership_roles"

    __table_args__ = (
        ForeignKeyConstraint(
            ["team_id", "person_id"],
            ["team_memberships.team_id", "team_memberships.person_id"],
            ondelete="CASCADE",
        ),
    )

    team_id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )
    person_id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )
    role_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("roles.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    )

    membership: Mapped[TeamMembershipORM] = relationship(back_populates="role_links")
