# Deal Manager Task
# Implemented task from lueyang-dev branch

class DealManager:
    def __init__(self):
        self.deals = []
    
    def add_deal(self, deal):
        self.deals.append(deal)
    
    def list_deals(self):
        return self.deals
