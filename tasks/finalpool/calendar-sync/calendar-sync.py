# Calendar Sync Task
# Implemented task from junteng_dev branch

class CalendarSync:
    def __init__(self):
        self.events = []
    
    def sync_event(self, event):
        self.events.append(event)
    
    def list_events(self):
        return self.events
