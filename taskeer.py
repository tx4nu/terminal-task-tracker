import json
import sys
import os

FILE_NAME = "tasks.json"

def load_tasks():
    """Loads tasks from the JSON file."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    """Saves the current tasks back to the JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def display_tasks(tasks):
    """Prints the to-do list in a clean, formatted way."""
    print("\n📝 Your Tasks:")
    print("-" * 35)
    if not tasks:
        print("✨ No tasks! You're all caught up.")
    for idx, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "❌"
        print(f"[{idx}] {status} {task['name']}")
    print("-" * 35 + "\n")

def main():
    """Handles the command line arguments and core logic."""
    args = sys.argv[1:]
    tasks = load_tasks()

    if len(args) == 0:
        # If no arguments are passed, just show the list
        display_tasks(tasks)
    elif args[0] == "add":
        # Join all words after 'add' into a single string
        task_name = " ".join(args[1:])
        if task_name:
            tasks.append({"name": task_name, "done": False})
            save_tasks(tasks)
            print(f"➕ Added: '{task_name}'")
        else:
            print("⚠️ Please specify a task to add.")
    elif args[0] == "done":
        try:
            task_id = int(args[1]) - 1
            tasks[task_id]["done"] = True
            save_tasks(tasks)
            print(f"✅ Marked task {task_id + 1} as done!")
        except (IndexError, ValueError):
            print("⚠️ Please provide a valid task number.")
    elif args[0] == "clear":
        # Keep only the tasks that are NOT done
        tasks = [t for t in tasks if not t["done"]]
        save_tasks(tasks)
        print("🧹 Cleared all completed tasks!")
    else:
        print("⚠️ Unknown command. Available commands: add, done, clear")

if __name__ == "__main__":
    main()
