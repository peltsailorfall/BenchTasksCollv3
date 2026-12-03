# Email Classification System Task
# Implemented task from jl_dev branch

class EmailClassificationSystem:
    def __init__(self):
        self.classifications = []
    
    def classify(self, email):
        self.classifications.append(email)
    
    def get_classifications(self):
        return self.classifications
