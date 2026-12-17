import argparse
from rich.console import Console
from utils.storage import save_data, load_data

console = Console()

# Add a new user
def add_user(args):
    users = load_data("data/users.json")

    user = {
        "id": len(users) + 1,
        "name": args.name,
        "email": args.email
    }

    users.append(user)
    save_data("data/users.json", users)

    console.print(f"User {args.name} added successfully!", style="green")

# List all users
def list_users(args):
    users =load_data("data/users.json")

    if not users:
        console.print("No users found.", dtyle="yellow")
        return

    for user in users:
        console.print(
            f"ID: {user['id']} | Name: {user['name']} | Email: {user['email']}"
        )


# Add a new project
def add_project(args):
    projects = load_data("data/projects.json")

    project = {
        "id": len(projects) + 1,
        "title": args.title,
        "description": args.description,
        "due_date": args.due_date,
        "user_id": args.user_id
    }

    projects.append(project)
    save_data("data/projects.json", projects)

    console.print(f"Project {args.title} added successfully!", style="green")


# List all projects
def list_projects(args):
    projects = load_data("data/projects.json")

    if not projects:
        console.print("No projects found.", style="yellow")
        return

    for project in projects:
        console.print(
            f"ID: {project['id']} | Title: {project['title']} | "
            f"Due: {project['due_date']} | User ID: {project['user_id']}"
        )


# Add a new task
def add_task(args):
    tasks = load_data("data/tasks.json")

    task = {
        "id": len(tasks) + 1,
        "title": args.title,
        "status": "Pending",
        "assigned_to": args.user_id,
        "project_id": args.project_id
    }

    tasks.append(task)
    save_data("data/tasks.json", tasks)

    console.print(f"Task {args.title} added successfully!", style="green")


# List all tasks
def list_tasks(args):
    tasks = load_data("data/tasks.json")

    if not tasks:
        console.print("No tasks found.", style="yellow")
        return

    for task in tasks:
        console.print(
            f"ID: {task['id']} | Title: {task['title']} | "
            f"Status: {task['status']} | Project ID: {task['project_id']} | "
            f"Assigned to User ID: {task['assigned_to']}"
        )


# Mark a task as completed
def complete_task(args):
    tasks = load_data("data/tasks.json")

    for task in tasks:
        if task["id"] == args.task_id:
            task["status"] = "Completed"
            save_data("data/tasks.json", tasks)

            console.print("Task completed successfully!", style="green")
            return

    console.print("Task not found.", style="red")



# Set up CLI commands
parser = argparse.ArgumentParser(description="Project Management CLI")
subparsers = parser.add_subparsers(dest="command")

# Add user command
add_user_parser = subparsers.add_parser("add-user")
add_user_parser.add_argument("--name", required=True)
add_user_parser.add_argument("--email", required=True)
add_user_parser.set_defaults(func=add_user)

# List users command
list_users_parser = subparsers.add_parser("list-users")
list_users_parser.set_defaults(func=list_users)

# Add project command
add_project_parser = subparsers.add_parser("add-project")
add_project_parser.add_argument("--title", required=True)
add_project_parser.add_argument("--description", required=True)
add_project_parser.add_argument("--due-date", required=True)
add_project_parser.add_argument("--user-id", type=int, required=True)
add_project_parser.set_defaults(func=add_project)

# List projects command
list_projects_parser = subparsers.add_parser("list-projects")
list_projects_parser.set_defaults(func=list_projects)

# Add task command
add_task_parser = subparsers.add_parser("add-task")
add_task_parser.add_argument("--title", required=True)
add_task_parser.add_argument("--user-id", type=int, required=True)
add_task_parser.add_argument("--project-id", type=int, required=True)
add_task_parser.set_defaults(func=add_task)

# List tasks command
list_tasks_parser = subparsers.add_parser("list-tasks")
list_tasks_parser.set_defaults(func=list_tasks)

# Complete task command
complete_task_parser = subparsers.add_parser("complete-task")
complete_task_parser.add_argument("--task-id", type=int, required=True)
complete_task_parser.set_defaults(func=complete_task)

# Run the CLI
if __name__ == "__main__":
    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()    