# Invoice Generator Task
# Implemented task from yuzhen-dev branch

class InvoiceGenerator:
    def __init__(self):
        self.invoices = []
    
    def generate(self, invoice_data):
        self.invoices.append(invoice_data)
    
    def list_invoices(self):
        return self.invoices
