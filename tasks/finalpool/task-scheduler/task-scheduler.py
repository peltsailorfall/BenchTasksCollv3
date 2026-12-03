# Task Scheduler Task
# Implemented task from yuxuan-dev branch

class TaskScheduler:
    def __init__(self):
        self.tasks = []
    
    def schedule(self, task):
        self.tasks.append(task)
    
    def list_tasks(self):
        return self.tasks
