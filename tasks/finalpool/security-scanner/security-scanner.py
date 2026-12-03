# Security Scanner Task
# Implemented task from xiaochen_dev branch

class SecurityScanner:
    def __init__(self):
        self.scan_results = []
    
    def scan(self, target):
        self.scan_results.append(target)
    
    def get_results(self):
        return self.scan_results
