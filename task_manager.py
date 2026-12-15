import argparse
import json
from pathlib import Path
from datetime import datetime
FILE_NAME = Path.home() / ".cli_task_manager.json"

def load_tasks():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

def validate_date(date):
    try:
        return datetime.strptime(
            date, "%Y-%m-%d"
        ).strftime("%Y-%m-%d") == date
    except ValueError:
        return False

def add_task(title, due_date):
    if not title.strip():
        raise ValueError("Task title cannot be empty!")

    if not validate_date(due_date):
        raise ValueError("Invalid date! Use YYYY-MM-DD.")

    tasks = load_tasks()

    task_id = max(
        (task["id"] for task in tasks), default=0
    ) + 1

    task = {
        "id": task_id,
        "title": title,
        "due_date": due_date,
        "status": "pending"
    }

    tasks.append(task)
    save_tasks(tasks)
    return task

def filter_tasks(tasks, status=None, due_date=None):
    if status:
        tasks = [
            task for task in tasks
            if task["status"] == status
        ]

    if due_date:
        tasks = [
            task for task in tasks
            if task["due_date"] == due_date
        ]

    return tasks

def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks(tasks)
            return True

    return False

def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    if len(updated_tasks) == len(tasks):
        return False

    save_tasks(updated_tasks)
    return True

def display_tasks(tasks):
    if not tasks:
        print("No tasks found!")
        return

    print("\n===== TASK LIST =====")

    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Due Date: {task['due_date']}")
        print(f"Status: {task['status']}")
        print("-" * 30)

def main():
    parser = argparse.ArgumentParser(
        description="CLI Task Manager"
    )

    subparsers = parser.add_subparsers(
        dest="command", required=True
    )

    add_parser = subparsers.add_parser(
        "add", help="Add a new task"
    )
    add_parser.add_argument("title")
    add_parser.add_argument("--due", required=True)

    list_parser = subparsers.add_parser(
        "list", help="List and filter tasks"
    )
    list_parser.add_argument(
        "--status", choices=["pending", "completed"]
    )
    list_parser.add_argument("--due")

    complete_parser = subparsers.add_parser(
        "complete", help="Complete a task"
    )
    complete_parser.add_argument("id", type=int)

    delete_parser = subparsers.add_parser(
        "delete", help="Delete a task"
    )
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        try:
            task = add_task(args.title, args.due)
            print(f"Task added successfully! ID: {task['id']}")
        except ValueError as error:
            parser.error(str(error))

    elif args.command == "list":
        if args.due and not validate_date(args.due):
            parser.error("Invalid date! Use YYYY-MM-DD.")

        tasks = filter_tasks(
            load_tasks(), args.status, args.due
        )
        display_tasks(tasks)

    elif args.command == "complete":
        if complete_task(args.id):
            print("Task completed successfully!")
        else:
            print("Task not found!")

    elif args.command == "delete":
        if delete_task(args.id):
            print("Task deleted successfully!")
        else:
            print("Task not found!")

if __name__ == "__main__":
    main()