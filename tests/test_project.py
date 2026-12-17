
from models.user import User
from models.project import Project


# Test creating a project
def test_create_project():
    user = User("Samson", "samson@gmail.com")

    project = Project(
        "CLI Tool",
        "Build a management system",
        "2027-01-30",
        user
    )

    assert project.title == "CLI Tool"
    assert project.description == "Build a management system"
    assert project.due_date == "2027-01-30"


# Test adding a project to a user
def test_user_has_project():
    user = User("John", "john@gmail.com")

    project = Project("Website", "Build a website", "2027-02-01", user)

    assert project in user.projects


# Test invalid project title
def test_invalid_project_title():
    user = User("Mary", "mary@gmail.com")

    try:
        Project("", "Description", "2027-02-01", user)
    except ValueError:
        assert True
    else:
        assert False
