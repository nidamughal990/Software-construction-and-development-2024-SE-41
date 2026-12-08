# view.py
# View: displays information and gets input from the user.

class TaskView:
    def show_menu(self):
        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

    def get_choice(self):
        return input("Enter your choice: ").strip()

    def get_task_title(self):
        return input("Enter task description: ").strip()

    def get_task_id(self):
        value = input("Enter task ID: ").strip()
        try:
            return int(value)
        except ValueError:
            return None

    def display_tasks(self, tasks):
        print("\n===== YOUR TASKS =====")
        if not tasks:
            print("No tasks are available.")
            return

        for task in tasks:
            status = "Completed" if task["completed"] else "Pending"
            print(f'{task["id"]}. {task["title"]} - {status}')

    def show_message(self, message):
        print(message)
