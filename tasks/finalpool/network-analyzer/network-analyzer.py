# Network Analyzer Task
# Implemented task from yuxuan-dev branch

class NetworkAnalyzer:
    def __init__(self):
        self.analyses = []
    
    def analyze(self, data):
        self.analyses.append(data)
    
    def get_analyses(self):
        return self.analyses
