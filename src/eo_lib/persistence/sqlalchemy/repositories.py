from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from eo_lib.domain.repositories.ports import (
	OrganizationRepository,
	PersonRepository,
	ProjectRepository,
	RoleRepository,
	TeamRepository,
)
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, RoleId, TeamId
from eo_lib.persistence.sqlalchemy.mappers import (
	apply_team_domain_to_orm,
	organization_to_domain,
	organization_to_orm,
	person_to_domain,
	person_to_orm,
	project_to_domain,
	project_to_orm,
	role_to_domain,
	role_to_orm,
	team_to_domain,
)
from eo_lib.persistence.sqlalchemy.models import (
	OrganizationORM,
	PersonORM,
	ProjectORM,
	RoleORM,
	TeamMembershipORM,
	TeamORM,
)


class SqlAlchemyOrganizationRepository(OrganizationRepository):
	def __init__(self, session: Session):
		self._session = session

	def get(self, organization_id: OrganizationId):
		orm = self._session.get(OrganizationORM, str(organization_id))
		return organization_to_domain(orm) if orm is not None else None

	def add(self, organization) -> None:
		self._session.merge(organization_to_orm(organization))

	def update(self, organization) -> None:
		self.add(organization)

	def delete(self, organization_id: OrganizationId) -> None:
		orm = self._session.get(OrganizationORM, str(organization_id))
		if orm is not None:
			self._session.delete(orm)

	def list(self):
		stmt = select(OrganizationORM).order_by(OrganizationORM.id)
		return [organization_to_domain(o) for o in self._session.scalars(stmt).all()]


class SqlAlchemyPersonRepository(PersonRepository):
	def __init__(self, session: Session):
		self._session = session

	def get(self, person_id: PersonId):
		orm = self._session.get(PersonORM, str(person_id))
		return person_to_domain(orm) if orm is not None else None

	def add(self, person) -> None:
		self._session.merge(person_to_orm(person))

	def update(self, person) -> None:
		self.add(person)

	def delete(self, person_id: PersonId) -> None:
		orm = self._session.get(PersonORM, str(person_id))
		if orm is not None:
			self._session.delete(orm)

	def list(self):
		stmt = select(PersonORM).order_by(PersonORM.id)
		return [person_to_domain(p) for p in self._session.scalars(stmt).all()]


class SqlAlchemyRoleRepository(RoleRepository):
	def __init__(self, session: Session):
		self._session = session

	def get(self, role_id: RoleId):
		orm = self._session.get(RoleORM, str(role_id))
		return role_to_domain(orm) if orm is not None else None

	def add(self, role) -> None:
		self._session.merge(role_to_orm(role))

	def update(self, role) -> None:
		self.add(role)

	def delete(self, role_id: RoleId) -> None:
		orm = self._session.get(RoleORM, str(role_id))
		if orm is not None:
			self._session.delete(orm)

	def list(self):
		stmt = select(RoleORM).order_by(RoleORM.id)
		return [role_to_domain(r) for r in self._session.scalars(stmt).all()]

	def list_by_organization(self, organization_id: OrganizationId):
		stmt = select(RoleORM).where(RoleORM.organization_id == str(organization_id))
		return [role_to_domain(r) for r in self._session.scalars(stmt).all()]


class SqlAlchemyTeamRepository(TeamRepository):
	def __init__(self, session: Session):
		self._session = session

	def get(self, team_id: TeamId):
		stmt = (
			select(TeamORM)
			.where(TeamORM.id == str(team_id))
			.options(
				joinedload(TeamORM.memberships).joinedload(TeamMembershipORM.role_links),
				joinedload(TeamORM.purposes),
			)
		)
		orm = self._session.scalars(stmt).unique().first()
		return team_to_domain(orm) if orm is not None else None

	def add(self, team) -> None:
		stmt = (
			select(TeamORM)
			.where(TeamORM.id == str(team.id))
			.options(
				joinedload(TeamORM.memberships).joinedload(TeamMembershipORM.role_links),
				joinedload(TeamORM.purposes),
			)
		)
		existing = self._session.scalars(stmt).unique().first()
		orm = existing or TeamORM(id=str(team.id), organization_id=str(team.organization_id), name=team.name)
		with self._session.no_autoflush:
			apply_team_domain_to_orm(team, orm)
			self._session.add(orm)

	def update(self, team) -> None:
		self.add(team)

	def delete(self, team_id: TeamId) -> None:
		orm = self._session.get(TeamORM, str(team_id))
		if orm is not None:
			self._session.delete(orm)

	def list(self):
		stmt = (
			select(TeamORM)
			.order_by(TeamORM.id)
			.options(
				joinedload(TeamORM.memberships).joinedload(TeamMembershipORM.role_links),
				joinedload(TeamORM.purposes),
			)
		)
		return [team_to_domain(t) for t in self._session.scalars(stmt).unique().all()]

	def list_by_organization(self, organization_id: OrganizationId):
		stmt = (
			select(TeamORM)
			.where(TeamORM.organization_id == str(organization_id))
			.options(
				joinedload(TeamORM.memberships).joinedload(TeamMembershipORM.role_links),
				joinedload(TeamORM.purposes),
			)
		)
		return [team_to_domain(t) for t in self._session.scalars(stmt).unique().all()]

	def list_by_project(self, project_id: ProjectId):
		stmt = (
			select(TeamORM)
			.where(TeamORM.project_id == str(project_id))
			.options(
				joinedload(TeamORM.memberships).joinedload(TeamMembershipORM.role_links),
				joinedload(TeamORM.purposes),
			)
		)
		return [team_to_domain(t) for t in self._session.scalars(stmt).unique().all()]

	def list_by_person(self, person_id: PersonId):
		stmt = (
			select(TeamORM)
			.join(TeamMembershipORM, TeamMembershipORM.team_id == TeamORM.id)
			.where(TeamMembershipORM.person_id == str(person_id))
			.options(
				joinedload(TeamORM.memberships).joinedload(TeamMembershipORM.role_links),
				joinedload(TeamORM.purposes),
			)
			.distinct()
		)
		return [team_to_domain(t) for t in self._session.scalars(stmt).unique().all()]


class SqlAlchemyProjectRepository(ProjectRepository):
	def __init__(self, session: Session):
		self._session = session

	def get(self, project_id: ProjectId):
		orm = self._session.get(ProjectORM, str(project_id))
		return project_to_domain(orm) if orm is not None else None

	def add(self, project) -> None:
		self._session.merge(project_to_orm(project))

	def update(self, project) -> None:
		self.add(project)

	def delete(self, project_id: ProjectId) -> None:
		orm = self._session.get(ProjectORM, str(project_id))
		if orm is not None:
			self._session.delete(orm)

	def list(self):
		stmt = select(ProjectORM).order_by(ProjectORM.id)
		return [project_to_domain(p) for p in self._session.scalars(stmt).all()]
