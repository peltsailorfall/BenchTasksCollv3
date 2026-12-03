# Price Tracker Task
# Implemented task from fan-dev branch

class PriceTracker:
    def __init__(self):
        self.prices = []
    
    def track(self, item, price):
        self.prices.append({'item': item, 'price': price})
    
    def get_prices(self):
        return self.prices
