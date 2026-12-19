import argparse
from models import Project, Task, User
from utils.storage import load_data, save_data


def add_user(args):
    data = load_data()
    if any(u["name"] == args.name for u in data["users"]):
        print(f"User '{args.name}' already exists.")
        return

    user = User(name=args.name, email=args.email)
    data["users"].append(user.to_dict())
    save_data(data)
    print(f"Added -> {user}")


def list_users(_args):
    data = load_data()
    if not data["users"]:
        print("No users found.")
        return

    for u in data["users"]:
        print(User.from_dict(u))


def add_project(args):
    data = load_data()
    user_record = next((u for u in data["users"] if u["name"] == args.user), None)
    if not user_record:
        print(f"User '{args.user}' not found.")
        return

    if any(p["title"] == args.title for p in data["projects"]):
        print(f"Project '{args.title}' already exists.")
        return

    project = Project(
        title=args.title,
        description=args.description,
        due_date=args.due_date,
        owner=args.user,
    )
    user = User.from_dict(user_record)
    user.add_project(project.title)

    user_record.update(user.to_dict())
    data["projects"].append(project.to_dict())
    save_data(data)
    print(f"Added -> {project}")


def list_projects(args):
    data = load_data()
    projects = [
        Project.from_dict(p)
        for p in data["projects"]
        if not args.user or p["owner"] == args.user
    ]
    if not projects:
        print("No projects found.")
        return

    for project in projects:
        print(project)


def add_task(args):
    data = load_data()
    project_record = next((p for p in data["projects"] if p["title"] == args.project), None)
    if not project_record:
        print(f"Project '{args.project}' not found.")
        return

    task = Task(
        title=args.title,
        project=args.project,
        assigned_to=args.assigned_to,
    )
    project = Project.from_dict(project_record)
    project.add_task(task.title)

    project_record.update(project.to_dict())
    data["tasks"].append(task.to_dict())
    save_data(data)
    print(f"Added -> {task}")


def complete_task(args):
    data = load_data()
    task_record = next(
        (
            t
            for t in data["tasks"]
            if t["project"] == args.project and t["title"] == args.title
        ),
        None,
    )
    if not task_record:
        print(f"Task '{args.title}' in project '{args.project}' not found.")
        return

    task = Task.from_dict(task_record)
    task.mark_complete()
    task_record.update(task.to_dict())
    save_data(data)
    print(f"Updated -> {task}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add_user = subparsers.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True)
    p_add_user.add_argument("--email", required=True)
    p_add_user.set_defaults(func=add_user)

    p_list_users = subparsers.add_parser("list-users", help="List all users")
    p_list_users.set_defaults(func=list_users)

    p_add_project = subparsers.add_parser("add-project", help="Add a new project")
    p_add_project.add_argument("--user", required=True)
    p_add_project.add_argument("--title", required=True)
    p_add_project.add_argument("--description", required=True)
    p_add_project.add_argument("--due-date", required=True)
    p_add_project.set_defaults(func=add_project)

    p_list_projects = subparsers.add_parser("list-projects", help="List projects")
    p_list_projects.add_argument("--user", required=False)
    p_list_projects.set_defaults(func=list_projects)

    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True)
    p_add_task.add_argument("--title", required=True)
    p_add_task.add_argument("--assigned-to", required=True)
    p_add_task.set_defaults(func=add_task)

    p_complete_task = subparsers.add_parser("complete-task", help="Mark a task complete")
    p_complete_task.add_argument("--project", required=True)
    p_complete_task.add_argument("--title", required=True)
    p_complete_task.set_defaults(func=complete_task)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()