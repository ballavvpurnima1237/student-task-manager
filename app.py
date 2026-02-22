import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if title == "":
        print("⚠ Task cannot be empty!")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("✅ Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks available.")
        return

    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✅ Done" if task["done"] else "⏳ Pending"
        print(f"{i}. {task['title']} [{status}]")


def mark_task_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to mark as done: "))
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["done"] = True
            save_tasks(tasks)
            print("✅ Task marked as done!")
        else:
            print("⚠ Invalid task number!")
    except ValueError:
        print("⚠ Please enter a valid number!")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to delete: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks(tasks)
            print(f"🗑 Deleted task: {removed_task['title']}")
        else:
            print("⚠ Invalid task number!")
    except ValueError:
        print("⚠ Please enter a valid number!")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== 🎓 Student Task Manager =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠ Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()