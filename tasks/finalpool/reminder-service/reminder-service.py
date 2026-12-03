# Reminder Service Task
# Implemented task from junteng_dev branch

class ReminderService:
    def __init__(self):
        self.reminders = []
    
    def add_reminder(self, reminder):
        self.reminders.append(reminder)
    
    def list_reminders(self):
        return self.reminders
