# Sales Pipeline Task
# Implemented task from lueyang-dev branch

class SalesPipeline:
    def __init__(self):
        self.deals = []
    
    def add_deal(self, deal):
        self.deals.append(deal)
    
    def get_pipeline(self):
        return self.deals
