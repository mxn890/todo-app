# Simple Console-Based Todo App
# Generated using Spec-Driven Development

tasks = []
task_id_counter = 1


def add_task(title):
    global task_id_counter
    if not title.strip():
        print("❌ Task title cannot be empty")
        return

    task = {
        "id": task_id_counter,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    task_id_counter += 1
    print("✅ Task added successfully")
    print(task)


def view_tasks():
    if not tasks:
        print("📭 No tasks found")
        return

    print("\n📋 Todo List:")
    for task in tasks:
        status = "✔️ Completed" if task["completed"] else "❌ Not Completed"
        print(f'ID: {task["id"]} | {task["title"]} | {status}')


def update_task(task_id, new_title):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_title
            print("✏️ Task updated successfully")
            return
    print("❌ Task not found")


def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("🗑️ Task deleted successfully")
            return
    print("❌ Task not found")


def mark_complete(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            print("🔁 Task completion status updated")
            return
    print("❌ Task not found")


def main():
    while True:
        print("\n--- Todo App ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            task_id = int(input("Enter task ID: "))
            new_title = input("Enter new title: ")
            update_task(task_id, new_title)

        elif choice == "4":
            task_id = int(input("Enter task ID: "))
            delete_task(task_id)

        elif choice == "5":
            task_id = int(input("Enter task ID: "))
            mark_complete(task_id)

        elif choice == "6":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid option")


main()
