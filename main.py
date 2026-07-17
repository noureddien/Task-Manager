#add more features: 1- Add multiple tasks at once, 2- Search tasks, 3- Sort tasks by title (alphabetically) or by status 4- Work on GUI?, 5- Do the git thing, 6- push to github repo, think of more feautures
import json
import os

# File path 
DB_FILE = os.path.join("data", "tasks.json")
# Data intialization and a check to verify if data directory and JSON file exist, if not creat them
def initialize_db():
    """Ensure the data directory and JSON file exist."""
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    if not os.path.exists(DB_FILE) or os.path.getsize(DB_FILE) == 0:
        with open(DB_FILE, "w") as f:
            json.dump([], f)
# Load tasks from the JSON file
def load_tasks():
    initialize_db()
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []
# Save task to the JSON file
def save_tasks(tasks):
    with open(DB_FILE, "w") as f:
        json.dump(tasks, f, indent=4)
# Add a new task
def add_task():
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return
    
    tasks = load_tasks()
    task_id = max([t["id"] for t in tasks], default=0) + 1 # Increase the last task ID by 1 
    
    new_task = {
        "id": task_id,
        "title": title,
        "done": False
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{title}' added successfully with ID: {task_id}.")
# View all tasks
def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("\nNo tasks found.")
        return
    
    print("\n--- Task List ---")
    for t in tasks:
        status = "✓ Done" if t["done"] else "✗ Pending"
        print(f"[{t['id']}] {t['title']} - {status}")
    print("-----------------")

# Delete a task
def delete_task():
    view_tasks()
    tasks = load_tasks()
    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    filtered_tasks = [t for t in tasks if t["id"] != task_id]
    if len(filtered_tasks) == len(tasks):
        print("Task ID not found.")
    else:
        save_tasks(filtered_tasks)
        print("Task deleted successfully.")

# Update an existing task
def update_task():
    view_tasks()
    tasks = load_tasks()
    try:
        task_id = int(input("\nEnter task ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    for t in tasks:
        if t["id"] == task_id:
            new_title = input("Enter new title (leave blank to keep current): ").strip()
            if new_title:
                t["title"] = new_title
                save_tasks(tasks)
                print("Task updated successfully.")
            return
    print("Task ID not found.")

def main():
    while True:
        print("\n=== Task Manager ===")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Delete Task")
        print("4. Update Task")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            update_task()
if __name__ == "__main__":
    main()