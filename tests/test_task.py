
from models.user import User
from models.project import Project
from models.task import Task


# Test creating a task
def test_create_task():
    user = User("Samson", "samson@gmail.com")
    project = Project("CLI Tool", "Build a management system", "2027-01-30", user)

    task = Task("Create login page", user, project)

    assert task.title == "Create login page"
    assert task.status == "Pending"
    assert task.assigned_to == user
    assert task.project == project


# Test completing a task
def test_complete_task():
    user = User("John", "john@gmail.com")
    project = Project("Website", "Build a website", "2027-02-01", user)

    task = Task("Build homepage", user, project)
    task.complete_task()

    assert task.status == "Completed"


# Test adding a task to a project
def test_project_has_task():
    user = User("Mary", "mary@gmail.com")
    project = Project("App", "Build an app", "2027-03-01", user)

    task = Task("Create dashboard", user, project)

    assert task in project.tasks


# Test invalid task title
def test_invalid_task_title():
    user = User("Peter", "peter@gmail.com")
    project = Project("App", "Build an app", "2027-03-01", user)

    try:
        Task("", user, project)
    except ValueError:
        assert True
    else:
        assert False
