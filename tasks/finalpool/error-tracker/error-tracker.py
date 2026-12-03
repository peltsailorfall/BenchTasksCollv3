# Error Tracker Task
# Implemented task from xiaochen_dev branch

class ErrorTracker:
    def __init__(self):
        self.errors = []
    
    def track_error(self, error):
        self.errors.append(error)
    
    def get_errors(self):
        return self.errors
