# Data Analytics Task
# Implemented task from ruige branch

class DataAnalytics:
    def __init__(self):
        self.data = []
    
    def analyze(self, dataset):
        self.data.append(dataset)
    
    def get_results(self):
        return self.data
