from __future__ import annotations

from eo_lib.domain.models.membership import TeamMembership
from eo_lib.domain.models.purpose import TeamPurpose
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.person import Person
from eo_lib.domain.models.project import Project
from eo_lib.domain.models.role import Role
from eo_lib.domain.models.team import Team
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, PurposeId, RoleId, TeamId
from eo_lib.persistence.sqlalchemy.models import (
	MembershipRoleORM,
	OrganizationORM,
	PersonORM,
	ProjectORM,
	RoleORM,
	TeamMembershipORM,
	TeamORM,
	TeamPurposeORM,
)


def organization_to_domain(orm: OrganizationORM) -> Organization:
	return Organization(id=OrganizationId(orm.id), name=orm.name)


def organization_to_orm(domain: Organization) -> OrganizationORM:
	return OrganizationORM(id=str(domain.id), name=domain.name)


def person_to_domain(orm: PersonORM) -> Person:
	return Person(id=PersonId(orm.id), name=orm.name)


def person_to_orm(domain: Person) -> PersonORM:
	return PersonORM(id=str(domain.id), name=domain.name)


def project_to_domain(orm: ProjectORM) -> Project:
	return Project(id=ProjectId(orm.id), name=orm.name)


def project_to_orm(domain: Project) -> ProjectORM:
	return ProjectORM(id=str(domain.id), name=domain.name)


def role_to_domain(orm: RoleORM) -> Role:
	return Role(
		id=RoleId(orm.id),
		organization_id=OrganizationId(orm.organization_id),
		name=orm.name,
	)


def role_to_orm(domain: Role) -> RoleORM:
	return RoleORM(
		id=str(domain.id),
		organization_id=str(domain.organization_id),
		name=domain.name,
	)


def team_to_domain(orm: TeamORM) -> Team:
	team = Team(
		id=TeamId(orm.id),
		organization_id=OrganizationId(orm.organization_id),
		project_id=ProjectId(orm.project_id) if orm.project_id is not None else None,
		name=orm.name,
		memberships=[],
		purposes=[],
	)

	for membership in getattr(orm, "memberships", []):
		role_ids = [RoleId(link.role_id) for link in getattr(membership, "role_links", [])]
		team.memberships.append(
			TeamMembership(person_id=PersonId(membership.person_id), role_ids=role_ids)
		)

	for purpose in getattr(orm, "purposes", []):
		team.purposes.append(
			TeamPurpose(id=PurposeId(purpose.id), statement=purpose.statement)
		)

	return team


def apply_team_domain_to_orm(domain: Team, orm: TeamORM) -> None:
	orm.id = str(domain.id)
	orm.organization_id = str(domain.organization_id)
	orm.project_id = str(domain.project_id) if getattr(domain, "project_id", None) is not None else None
	orm.name = domain.name

	orm.memberships.clear()
	for membership in domain.memberships:
		membership_orm = TeamMembershipORM(
			team_id=str(domain.id),
			person_id=str(membership.person_id),
		)
		membership_orm.role_links = [
			MembershipRoleORM(
				team_id=str(domain.id),
				person_id=str(membership.person_id),
				role_id=str(role_id),
			)
			for role_id in membership.role_ids
		]
		orm.memberships.append(membership_orm)

	orm.purposes.clear()
	for purpose in getattr(domain, "purposes", []):
		orm.purposes.append(
			TeamPurposeORM(
				team_id=str(domain.id),
				id=str(purpose.id),
				statement=purpose.statement,
			)
		)
