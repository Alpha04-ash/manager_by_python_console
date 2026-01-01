from user.manager import UserManager
from tasks.manager import TaskManager
import sys

def main():
    user_mgr = UserManager()
    task_mgr = TaskManager()
    current_user = None

    while True:
        if not current_user:
            print("\n=== SYSTEM MENU ===")
            print("1. Register")
            print("2. Login")
            print("3. Exit")
            choice = input("Select an option: ")

            if choice == "1":
                username = input("Enter username: ")
                password = input("Enter password: ")
                success, msg = user_mgr.register(username, password)
                print(msg)
            elif choice == "2":
                username = input("Enter username: ")
                password = input("Enter password: ")
                success, msg = user_mgr.login(username, password)
                print(msg)
                if success:
                    current_user = username
            elif choice == "3":
                print("Goodbye!")
                sys.exit()
            else:
                print("Invalid choice.")
        else:
            print(f"\n=== USER MENU ({current_user}) ===")
            print("1. Add Task")
            print("2. View All Tasks")
            print("3. Mark Task Completed")
            print("4. Delete Task")
            print("5. View Priority Summary")
            print("6. Logout")
            choice = input("Select an option: ")

            if choice == "1":
                title = input("Task title: ")
                priority = input("Priority (High/Medium/Low): ") or "Medium"
                desc = input("Description: ")
                tid = task_mgr.add_task(title, priority, desc)
                print(f"Task created with ID: {tid}")
            elif choice == "2":
                tasks = task_mgr.get_all_tasks()
                if not tasks:
                    print("No tasks found.")
                for t in tasks:
                    print(f"[{t['id']}] {t['title']} - {t['status']} ({t['priority']})")
            elif choice == "3":
                tid = input("Enter Task ID: ")
                if task_mgr.mark_completed(tid):
                    print("Task marked as completed.")
                else:
                    print("Task not found.")
            elif choice == "4":
                tid = input("Enter Task ID: ")
                if task_mgr.delete_task(tid):
                    print("Task deleted.")
                else:
                    print("Task not found.")
            elif choice == "5":
                print(f"Summary: {task_mgr.get_priority_summary()}")
            elif choice == "6":
                user_mgr.logout(current_user)
                print(f"Logged out {current_user}")
                current_user = None
            else:
                print("Invalid choice.")

if __name__ == "__main__":
    main()
