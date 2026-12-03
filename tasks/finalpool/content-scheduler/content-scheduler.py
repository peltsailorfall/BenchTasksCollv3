# Content Scheduler Task
# Implemented task from gyy branch

class ContentScheduler:
    def __init__(self):
        self.schedule = []
    
    def schedule_content(self, item):
        self.schedule.append(item)
    
    def get_schedule(self):
        return self.schedule
