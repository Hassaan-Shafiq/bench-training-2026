from typing import List
from dataclasses import dataclass
from datetime import datetime
import json
import os,sys
from dataclasses import asdict

#Model for Tasks
@dataclass
class TaskDTO:
    id: int
    title: str
    status: str
    created_at: datetime


class TaskManager:
    def __init__(self):
        self.tasks : List[TaskDTO] = []
        self.taskStartingId=0

    def add_task(self, title: str):
        file_name = "tasks.json"
        if os.path.exists(file_name):
            with open(file_name, "r") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []
        else:
            data = []

        # Create new task
        self.taskStartingId = len(data) + 1
        task = TaskDTO(
            id=self.taskStartingId,
            title=title,
            status="todo",
            created_at=datetime.now()
        )

        # Append and save
        data.append(asdict(task))

        with open(file_name, "w") as f:
            json.dump(data, f, indent=4, default=str)

        print("Added task:", title)

    def complete_task(self, id: int):
        file_name = "tasks.json"

        if not os.path.exists(file_name):
            print("No tasks found")
            return False

        with open(file_name, "r") as f:
            data = json.load(f)

        for task in data:
            if task["id"] == id:
                task["status"] = "done"
                print("Task updated:", task["title"])

                with open(file_name, "w") as f:
                    json.dump(data, f, indent=4)
                return True

        print("No task found for id:", id)
        return False

    def list_tasks(self):
        file_name = "tasks.json"

        if not os.path.exists(file_name):
            print("No tasks found")
            return

        with open(file_name, "r") as f:
            data = json.load(f)

        for task in data:
            print(task)

    def delete_task(self, id: int):
        file_name = "tasks.json"

        if not os.path.exists(file_name):
            print("No tasks found")
            return

        with open(file_name, "r") as f:
            data = json.load(f)

        new_data = [task for task in data if task["id"] != id]

        if len(new_data) == len(data):
            print("No task found for id:", id)
            return

        with open(file_name, "w") as f:
            json.dump(new_data, f, indent=4)

        print("Task deleted")



task_manager = TaskManager()

args = sys.argv

if len(args) < 2:
    print("Usage: python tasks.py <command>")
else:
    command = args[1]

    if command == "add":
        title = args[2]
        task_manager.add_task(title)

    elif command == "done":
        task_id = int(args[2])
        task_manager.complete_task(task_id)

    elif command == "list":
        task_manager.list_tasks()

    elif command == "delete":
        task_id = int(args[2])
        task_manager.delete_task(task_id)

    else:
        print("Unknown command")