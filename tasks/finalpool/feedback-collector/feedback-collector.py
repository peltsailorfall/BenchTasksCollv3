# Feedback Collector Task
# Implemented task from lv branch

class FeedbackCollector:
    def __init__(self):
        self.feedback = []
    
    def collect(self, feedback):
        self.feedback.append(feedback)
    
    def get_feedback(self):
        return self.feedback
