# CMS Builder Task
# Implemented task from gyy branch

class CMSBuilder:
    def __init__(self):
        self.pages = []
    
    def create_page(self, page):
        self.pages.append(page)
    
    def list_pages(self):
        return self.pages
