# Follow Up Reminder Task
# Implemented task from lueyang-dev branch

class FollowUpReminder:
    def __init__(self):
        self.reminders = []
    
    def remind(self, reminder):
        self.reminders.append(reminder)
    
    def get_reminders(self):
        return self.reminders
