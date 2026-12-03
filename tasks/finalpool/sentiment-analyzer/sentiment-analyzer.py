# Sentiment Analyzer Task
# Implemented task from lv branch

class SentimentAnalyzer:
    def __init__(self):
        self.results = []
    
    def analyze(self, text):
        self.results.append(text)
    
    def get_results(self):
        return self.results
