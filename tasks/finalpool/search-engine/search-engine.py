# Search Engine Task
# Implemented task from wenshuo-dev branch

class SearchEngine:
    def __init__(self):
        self.index = []
    
    def index_content(self, content):
        self.index.append(content)
    
    def search(self, query):
        return [item for item in self.index if query in str(item)]
