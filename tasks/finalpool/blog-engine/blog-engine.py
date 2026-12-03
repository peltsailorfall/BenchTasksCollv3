# Blog Engine Task
# Implemented task from gyy branch

class BlogEngine:
    def __init__(self):
        self.posts = []
    
    def create_post(self, title, content):
        self.posts.append({'title': title, 'content': content})
    
    def get_posts(self):
        return self.posts
