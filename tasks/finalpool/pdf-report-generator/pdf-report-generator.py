# PDF Report Generator Task
# Implemented task from jl_dev branch

class PDFReportGenerator:
    def __init__(self):
        self.reports = []
    
    def generate(self, data):
        self.reports.append(data)
    
    def list_reports(self):
        return self.reports
