# Monitoring Agent Task
# Implemented task from xiaochen_dev branch

class MonitoringAgent:
    def __init__(self):
        self.metrics = []
    
    def collect_metric(self, metric):
        self.metrics.append(metric)
    
    def get_metrics(self):
        return self.metrics
