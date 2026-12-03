# Payment Processor Task
# Implemented task from yuzhen-dev branch

class PaymentProcessor:
    def __init__(self):
        self.payments = []
    
    def process(self, payment):
        self.payments.append(payment)
    
    def get_payments(self):
        return self.payments
