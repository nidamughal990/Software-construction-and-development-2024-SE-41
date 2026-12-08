# main.py
# Entry point: creates the Model, View, and Controller objects.

from model import TaskModel
from view import TaskView
from controller import TaskController

model = TaskModel()
view = TaskView()
controller = TaskController(model, view)

controller.run()
