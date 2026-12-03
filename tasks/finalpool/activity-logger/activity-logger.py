# Activity Logger Task
# Implemented task from lueyang-dev branch

class ActivityLogger:
    def __init__(self):
        self.activities = []
    
    def log(self, activity):
        self.activities.append(activity)
    
    def get_activities(self):
        return self.activities
