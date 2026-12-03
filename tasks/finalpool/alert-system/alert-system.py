# Alert System Task
# Implemented task from yuzhen-dev branch

class AlertSystem:
    def __init__(self):
        self.alerts = []
    
    def send_alert(self, message):
        self.alerts.append(message)
    
    def get_alerts(self):
        return self.alerts
