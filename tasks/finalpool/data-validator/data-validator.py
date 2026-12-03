# Data Validator Task
# Implemented task from yuzhen-dev branch

class DataValidator:
    def __init__(self):
        self.validations = []
    
    def validate(self, data):
        self.validations.append(data)
    
    def get_validations(self):
        return self.validations
