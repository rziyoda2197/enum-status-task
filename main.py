from enum import Enum

class Status(Enum):
    PENDING = 1
    IN_PROGRESS = 2
    DONE = 3

class Task:
    def __init__(self, status: Status):
        self.status = status

    def update_status(self, new_status: Status):
        self.status = new_status

# Misol:
task = Task(Status.PENDING)
print(task.status)  # PENDING

task.update_status(Status.IN_PROGRESS)
print(task.status)  # IN_PROGRESS

task.update_status(Status.DONE)
print(task.status)  # DONE
