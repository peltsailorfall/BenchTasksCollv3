# Template Engine Task
# Implemented task from zhaochen branch

class TemplateEngine:
    def __init__(self):
        self.templates = []
    
    def render(self, template, context):
        self.templates.append({'template': template, 'context': context})
    
    def get_templates(self):
        return self.templates
