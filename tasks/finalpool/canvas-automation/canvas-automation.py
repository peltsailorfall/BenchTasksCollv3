# Canvas Automation Task
# Implemented task from ruige branch

class CanvasAutomation:
    def __init__(self):
        self.actions = []
    
    def automate(self, action):
        self.actions.append(action)
    
    def get_actions(self):
        return self.actions
