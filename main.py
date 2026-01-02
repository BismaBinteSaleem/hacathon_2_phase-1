import shlex
import sys
import os
from datetime import datetime

# ANSI Colors for colorful output
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"

# Enable colors on Windows legacy consoles
if os.name == 'nt':
    os.system('')

# [Task]: T-001
# Global in-memory storage
tasks = []

def add_task(args):
    # [Task]: T-002
    if not args:
        print(f"{Colors.RED}Error: Title is required.{Colors.RESET}")
        return

    title = args[0]
    description = args[1] if len(args) > 1 else ""

    if len(title) > 200:
        print(f"{Colors.RED}Error: Title cannot exceed 200 characters.{Colors.RESET}")
        return

    # Generate ID: max ID + 1, or 1 if empty
    new_id = 1
    if tasks:
        new_id = max(t["id"] for t in tasks) + 1

    new_task = {
        "id": new_id,
        "title": title,
        "description": description,
        "completed": False
    }
    tasks.append(new_task)
    print(f"{Colors.GREEN}Task '{title}' added successfully! (ID: {new_id}){Colors.RESET}")

def list_tasks():
    # [Task]: T-003
    if not tasks:
        print(f"{Colors.YELLOW}No tasks yet! Add one to get started.{Colors.RESET}")
        return

    print(f"\n{Colors.BOLD}{Colors.CYAN}--- All Tasks ---{Colors.RESET}")
    for task in tasks:
        status = f"{Colors.GREEN}Yes{Colors.RESET}" if task["completed"] else f"{Colors.RED}No{Colors.RESET}"
        print(f"{Colors.MAGENTA}ID:{task['id']}{Colors.RESET} | {Colors.BOLD}{task['title']}{Colors.RESET} | Desc: {task['description']} | Completed: {status}")
    print(f"{Colors.CYAN}-----------------{Colors.RESET}\n")

def update_task(args):
    # [Task]: T-004
    if len(args) < 1:
        print(f"{Colors.RED}Error: Task ID is required.{Colors.RESET}")
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print(f"{Colors.RED}Error: Invalid Task ID!{Colors.RESET}")
        return

    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        print(f"{Colors.RED}Task with ID {task_id} not found!{Colors.RESET}")
        return

    # args[1] is title, args[2] is description
    new_title = args[1] if len(args) > 1 else ""
    new_desc = args[2] if len(args) > 2 else ""

    if not new_title and not new_desc:
        print(f"{Colors.YELLOW}No updates provided.{Colors.RESET}")
        return

    if new_title:
        task["title"] = new_title
    if new_desc:
        task["description"] = new_desc

    print(f"{Colors.BLUE}Task ID:{task_id} updated successfully!{Colors.RESET}")

def delete_task(args):
    # [Task]: T-005
    if not args:
        print(f"{Colors.RED}Error: Task ID is required.{Colors.RESET}")
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print(f"{Colors.RED}Error: Invalid Task ID!{Colors.RESET}")
        return

    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        print(f"{Colors.RED}Task with ID {task_id} not found!{Colors.RESET}")
        return

    tasks.remove(task)
    print(f"{Colors.GREEN}Task ID:{task_id} deleted successfully!{Colors.RESET}")

def complete_task(args):
    # [Task]: T-006
    if not args:
        print(f"{Colors.RED}Error: Task ID is required.{Colors.RESET}")
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print(f"{Colors.RED}Error: Invalid Task ID!{Colors.RESET}")
        return

    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        print(f"{Colors.RED}Task with ID {task_id} not found!{Colors.RESET}")
        return

    task["completed"] = not task["completed"]
    
    if task["completed"]:
        print(f"{Colors.GREEN}Task ID:{task_id} marked as completed! \u2713{Colors.RESET}")
    else:
        print(f"{Colors.YELLOW}Task ID:{task_id} marked as incomplete!{Colors.RESET}")

def show_todays_schedule():
    # [New feature] colorful menu & today's schedule
    today_keywords = ["today", "aj", "aaj", "morning", "evening", "tonight", "afternoon", "noon", "pm", "am"]
    
    print(f"\n{Colors.BOLD}{Colors.GREEN}🌟 Today's Schedule 🌟{Colors.RESET}")
    
    relevant_tasks = []
    for task in tasks:
        # Check text in title or description (case-insensitive)
        content = (task['title'] + " " + task['description']).lower()
        if any(kw in content for kw in today_keywords):
            relevant_tasks.append(task)
    
    if not relevant_tasks:
        print(f"{Colors.YELLOW}   No specific tasks found for today.{Colors.RESET}")
        print(f"{Colors.YELLOW}   (Tip: Add tasks with words like 'today', 'morning', '9am' to see them here){Colors.RESET}")
    else:
        for i, task in enumerate(relevant_tasks, 1):
            status_icon = "\u2713" if task['completed'] else "\u25cb"
            print(f"   {Colors.CYAN}{i}.{Colors.RESET} {Colors.BOLD}{Colors.BLUE}{task['title']}{Colors.RESET} {Colors.YELLOW}({status_icon}){Colors.RESET}")
            if task['description']:
                print(f"      {Colors.WHITE}{task['description']}{Colors.RESET}")
    print("")

def print_menu():
    # [New feature] colorful menu & today's schedule
    print(f"\n{Colors.BOLD}{Colors.GREEN}Welcome to My Todo App!{Colors.RESET}")
    print(f"{Colors.CYAN}----------------------------------------{Colors.RESET}")
    print(f"{Colors.GREEN}1. Add new task{Colors.RESET}")
    print(f"{Colors.YELLOW}2. View all tasks{Colors.RESET}")
    print(f"{Colors.BLUE}3. Update a task{Colors.RESET}")
    print(f"{Colors.RED}4. Delete a task{Colors.RESET}")
    print(f"{Colors.MAGENTA}5. Mark task as complete/incomplete{Colors.RESET}")
    print(f"{Colors.CYAN}6. Show my today's schedule{Colors.RESET}")
    print(f"{Colors.WHITE}7. Exit{Colors.RESET}")

def main():
    # [Task]: T-001, T-007
    while True:
        try:
            print_menu()
            command_input = input(f"{Colors.BOLD}Enter command or number: {Colors.RESET}").strip()
            
            if not command_input:
                continue

            # Parse command
            parts = shlex.split(command_input)
            command = parts[0].lower()
            args = parts[1:]

            # Map numbers to commands or execute direct commands
            if command == "1":
                t = input(f"{Colors.CYAN}Enter title: {Colors.RESET}")
                d = input(f"{Colors.CYAN}Enter description (optional): {Colors.RESET}")
                add_task([t, d])
            elif command == "add":
                add_task(args)
                
            elif command == "2" or command == "list":
                list_tasks()
                input(f"{Colors.WHITE}Press Enter to continue...{Colors.RESET}")
                
            elif command == "3":
                tid = input(f"{Colors.CYAN}Enter Task ID to update: {Colors.RESET}")
                t = input(f"{Colors.CYAN}New title (leave empty to keep): {Colors.RESET}")
                d = input(f"{Colors.CYAN}New description (leave empty to keep): {Colors.RESET}")
                update_task([tid, t, d])
            elif command == "update":
                update_task(args)
                
            elif command == "4":
                tid = input(f"{Colors.RED}Enter Task ID to delete: {Colors.RESET}")
                delete_task([tid])
            elif command == "delete":
                delete_task(args)
                
            elif command == "5":
                tid = input(f"{Colors.MAGENTA}Enter Task ID to toggle status: {Colors.RESET}")
                complete_task([tid])
            elif command == "complete":
                complete_task(args)
                
            elif command == "6" or command == "today":
                show_todays_schedule()
                input(f"{Colors.WHITE}Press Enter to continue...{Colors.RESET}")
                
            elif command == "7" or command == "exit":
                print(f"{Colors.GREEN}Goodbye! Have a productive day!{Colors.RESET}")
                sys.exit(0)
            else:
                print(f"{Colors.RED}Unknown command. Please try again.{Colors.RESET}")
        
        except ValueError as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.RED}An unexpected error occurred: {e}{Colors.RESET}")

if __name__ == "__main__":
    main()
