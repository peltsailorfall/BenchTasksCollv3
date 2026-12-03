# QR Generator Task
# Implemented task from junxian_dev branch

class QRGenerator:
    def __init__(self):
        self.codes = []
    
    def generate(self, data):
        self.codes.append(data)
    
    def get_codes(self):
        return self.codes
