import json
import os

# Color coding
RESET = "\033[0m"
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
YELLOW = "\033[93m"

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


# Add new tasks
def add_task():
    tasks = load_tasks()
    print(f"{YELLOW}\n--- Add Multiple Tasks ---{RESET}")
    print(f"{YELLOW}Enter a task title and press Enter. When you are done, type {RESET}{RED}'q'{RESET}{YELLOW}.{RESET}")
    
    tasks_added = 0
    while True:
        title = input(f"{YELLOW}\nEnter task title (or {RESET}{RED}'q'{RESET}{YELLOW} to stop): {RESET}").strip()
        
        if title.lower() == 'q': 
            break
            
        if not title:
            print(f"{RED}Error: Task title cannot be empty.{RESET}")
            continue

        task_id = max([t["id"] for t in tasks], default=0) + 1 # Increase the last task ID by 1
        
        new_task = {
            "id": task_id,
            "title": title,
            "done": False
        }
        tasks.append(new_task)
        tasks_added += 1
        print(f"{GREEN}-> Added: '{title}' (ID: {task_id}){RESET}")

    if tasks_added > 0:                                         # Save all tasks
        save_tasks(tasks)
        print(f"{GREEN}\nSuccessfully saved {tasks_added} new task(s).{RESET}")
    else:
        print(f"{YELLOW}\nNo tasks were added.{RESET}")

# View all tasks
def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print(f"{RED}\nNo tasks found.{RESET}")
        return
    
    print(f"{GREEN}\n--- Task List ---{RESET}")
    for t in tasks:
        status = f" 🟢 {GREEN}Done{RESET}" if t["done"] else f" 🟡{YELLOW} Pending{RESET}"              # List tasks and add their status at the end
        print(f"{BLUE}[{t['id']}] {t['title']} - {status}{RESET}")
    print("-----------------")


# Delete a task
def delete_task():
    view_tasks()
    tasks = load_tasks()
    
    user_input = input(f"{YELLOW}\nEnter task ID to delete {RESET}{RED}(or type {RESET}{YELLOW}'q'{RESET}{RED} to cancel){RESET}{YELLOW}: {RESET}").strip()
    if user_input.lower() == 'q':
        print(f"{RED}Operation cancelled.{RESET}")
        return

    try:
        task_id = int(user_input)
    except ValueError:
        print(f"{RED}Invalid ID.{RESET}")
        return
    
    filtered_tasks = [t for t in tasks if t["id"] != task_id]
    if len(filtered_tasks) == len(tasks):
        print(f"{RED}Task ID not found.{RESET}")
    else:
        save_tasks(filtered_tasks)
        print(f"{RED}Task deleted successfully.{RESET}")


# Update an existing task
def update_task():
    view_tasks()
    tasks = load_tasks()
    
    user_input = input(f"{YELLOW}\nEnter task ID to update {RESET}{RED}(or type {RESET}{YELLOW}'q'{RESET}{RED} to cancel){RESET}{YELLOW}: {RESET}").strip()
    if user_input.lower() == 'q':
        print(f"{YELLOW}Operation cancelled.{RESET}")
        return

    try:
        task_id = int(user_input)
    except ValueError:
        print(f"{RED}Invalid ID.{RESET}")
        return
    
    for t in tasks:
        if t["id"] == task_id:
            new_title = input(f"{YELLOW}Enter new title (leave blank to keep current): {RESET}").strip()
            if new_title:
                t["title"] = new_title
                save_tasks(tasks)
                print(f"{GREEN}Task updated successfully.{RESET}")
            return
    print(f"{RED}Task ID not found.{RESET}")
    

# Mark a task as done
def mark_done():
    view_tasks()
    tasks = load_tasks()
    
    user_input = input(f"{YELLOW}\nEnter task ID to mark as done {RESET}{RED}(or type {RESET}{YELLOW}'q'{RESET}{RED} to cancel){RESET}{YELLOW}: {RESET}").strip()
    if user_input.lower() == 'q':
        print(f"{YELLOW}Operation cancelled.{RESET}")
        return

    try:
        task_id = int(user_input)
    except ValueError:
        print(f"{RED}Invalid ID.{RESET}")
        return
    
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"{GREEN}Task {task_id} marked as done.{RESET}")
            return
    print(f"{RED}Task ID not found.{RESET}")


# Switch case for options and program layout
def main():
    while True:
        print(f"{GREEN}\n=== Task Manager === {RESET}")
        print(f"{BLUE}1. Add New Tasks")
        print("2. View All Tasks")
        print("3. Delete Task")
        print("4. Update Task")
        print("5. Mark Task as Done")
        print(f"6. Exit{RESET}")

        choice = input(f"{YELLOW}Choose an option (1-6): {RESET}").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            update_task()
        elif choice == "5":
            mark_done()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()