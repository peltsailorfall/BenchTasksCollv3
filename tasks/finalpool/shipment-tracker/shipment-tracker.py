# Shipment Tracker Task
# Implemented task from junteng_dev branch

class ShipmentTracker:
    def __init__(self):
        self.shipments = []
    
    def track(self, shipment):
        self.shipments.append(shipment)
    
    def get_shipments(self):
        return self.shipments
