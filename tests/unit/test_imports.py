def test_can_import_package():
    import eo_lib  # noqa: F401


def test_version_is_set():
    import eo_lib

    assert isinstance(eo_lib.__version__, str)
    assert eo_lib.__version__


def test_team_social_model_exports_are_stable():
    from eo_lib import (
        MembershipInTeam,
        NotFoundError,
        Organization,
        OrganizationalTeam,
        Person,
        Project,
        ProjectTeam,
        PurposeId,
        Role,
        Team,
        TeamId,
        TeamMembership,
        TeamPurpose,
        TeamService,
        ValidationError,
    )

    assert TeamService
    assert Team
    assert TeamMembership
    assert TeamPurpose
    assert PurposeId
    assert Organization
    assert Person
    assert Role
    assert Project
    assert ProjectTeam
    assert OrganizationalTeam
    assert MembershipInTeam
    assert ValidationError
    assert NotFoundError
