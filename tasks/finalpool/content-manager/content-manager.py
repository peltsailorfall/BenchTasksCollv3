# Content Manager Task
# Implemented task from yuxuan-dev branch

class ContentManager:
    def __init__(self):
        self.content = []
    
    def add_content(self, item):
        self.content.append(item)
    
    def list_content(self):
        return self.content
