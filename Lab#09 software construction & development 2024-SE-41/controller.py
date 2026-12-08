# controller.py
# Controller: connects the Model and the View and controls the application.

class TaskController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        while True:
            self.view.show_menu()
            choice = self.view.get_choice()

            if choice == "1":
                title = self.view.get_task_title()
                if title:
                    self.model.add_task(title)
                    self.view.show_message("Task added successfully.")
                else:
                    self.view.show_message("Task description cannot be empty.")

            elif choice == "2":
                tasks = self.model.get_tasks()
                self.view.display_tasks(tasks)

            elif choice == "3":
                task_id = self.view.get_task_id()
                if task_id is None:
                    self.view.show_message("Please enter a valid numeric ID.")
                elif self.model.complete_task(task_id):
                    self.view.show_message("Task marked as completed.")
                else:
                    self.view.show_message("Task ID was not found.")

            elif choice == "4":
                task_id = self.view.get_task_id()
                if task_id is None:
                    self.view.show_message("Please enter a valid numeric ID.")
                elif self.model.delete_task(task_id):
                    self.view.show_message("Task deleted successfully.")
                else:
                    self.view.show_message("Task ID was not found.")

            elif choice == "5":
                self.view.show_message("Thank you for using Task Manager.")
                break

            else:
                self.view.show_message("Invalid choice. Please select 1 to 5.")
