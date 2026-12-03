# Order Processor Task
# Implemented task from junteng_dev branch

class OrderProcessor:
    def __init__(self):
        self.orders = []
    
    def process(self, order):
        self.orders.append(order)
    
    def list_orders(self):
        return self.orders
