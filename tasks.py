import json
import sys
from pathlib import Path

TASKS_FILE = Path("tasks.json")
PRIORITIES = {"low": 1, "medium": 2, "high": 3}
PRIORITY_LABELS = {1: "low", 2: "medium", 3: "high"}


def load_tasks():
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text())
    return []


def save_tasks(tasks):
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))


def list_tasks(tasks):
    if not tasks:
        print("No tasks.")
        return
    sorted_tasks = sorted(enumerate(tasks, 1), key=lambda x: x[1].get("priority", 2), reverse=True)
    for i, task in sorted_tasks:
        status = "x" if task["done"] else " "
        priority = PRIORITY_LABELS.get(task.get("priority", 2), "medium")
        print(f"{i}. [{status}] ({priority}) {task['title']}")


def add_task(tasks, title, priority="medium"):
    if priority not in PRIORITIES:
        print(f"Invalid priority '{priority}'. Use: low, medium, high")
        return
    tasks.append({"title": title, "done": False, "priority": PRIORITIES[priority]})
    save_tasks(tasks)
    print(f"Added: {title} [{priority}]")


def delete_task(tasks, index):
    task = tasks.pop(index - 1)
    save_tasks(tasks)
    print(f"Deleted: {task['title']}")


def edit_task(tasks, index, new_title):
    tasks[index - 1]["title"] = new_title
    save_tasks(tasks)
    print(f"Updated task {index}: {new_title}")


def clear_tasks():
    save_tasks([])
    print("All tasks cleared.")


def suggest_task(tasks):
    candidates = [t for t in tasks if not t["done"]]
    if not candidates:
        print("No incomplete tasks.")
        return
    best = max(candidates, key=lambda t: t.get("priority", 2))
    priority = PRIORITY_LABELS.get(best.get("priority", 2), "medium")
    print(f"Suggested: ({priority}) {best['title']}")


def prioritize_task(tasks, index, priority):
    if priority not in PRIORITIES:
        print(f"Invalid priority '{priority}'. Use: low, medium, high")
        return
    tasks[index - 1]["priority"] = PRIORITIES[priority]
    save_tasks(tasks)
    print(f"Task {index} set to {priority} priority")


def toggle_task(tasks, index):
    task = tasks[index - 1]
    task["done"] = not task["done"]
    save_tasks(tasks)
    status = "done" if task["done"] else "not done"
    print(f"Task {index} marked {status}")


def main():
    tasks = load_tasks()
    args = sys.argv[1:]

    if not args or args[0] == "list":
        list_tasks(tasks)
    elif args[0] == "add" and len(args) > 1:
        if args[-1] in PRIORITIES:
            add_task(tasks, " ".join(args[1:-1]), priority=args[-1])
        else:
            add_task(tasks, " ".join(args[1:]))
    elif args[0] == "delete" and len(args) == 2:
        delete_task(tasks, int(args[1]))
    elif args[0] == "edit" and len(args) > 2:
        edit_task(tasks, int(args[1]), " ".join(args[2:]))
    elif args[0] == "toggle" and len(args) == 2:
        toggle_task(tasks, int(args[1]))
    elif args[0] == "clear":
        clear_tasks()
    elif args[0] == "suggest":
        suggest_task(tasks)
    elif args[0] == "priority" and len(args) == 3:
        prioritize_task(tasks, int(args[1]), args[2])
    else:
        print("Usage:")
        print("  python3 tasks.py list")
        print("  python3 tasks.py add <title> [low|medium|high]")
        print("  python3 tasks.py delete <number>")
        print("  python3 tasks.py edit <number> <new title>")
        print("  python3 tasks.py toggle <number>")
        print("  python3 tasks.py priority <number> <low|medium|high>")
        print("  python3 tasks.py suggest")
        print("  python3 tasks.py clear")


if __name__ == "__main__":
    main()
