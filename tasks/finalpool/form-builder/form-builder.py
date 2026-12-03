# Form Builder Task
# Implemented task from yuzhen-dev branch

class FormBuilder:
    def __init__(self):
        self.forms = []
    
    def build(self, form):
        self.forms.append(form)
    
    def list_forms(self):
        return self.forms
