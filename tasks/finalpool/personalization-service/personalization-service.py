# Personalization Service Task
# Implemented task from lv branch

class PersonalizationService:
    def __init__(self):
        self.preferences = []
    
    def set_preference(self, preference):
        self.preferences.append(preference)
    
    def get_preferences(self):
        return self.preferences
