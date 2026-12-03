# Social Publisher Task
# Implemented task from gyy branch

class SocialPublisher:
    def __init__(self):
        self.posts = []
    
    def publish(self, post):
        self.posts.append(post)
    
    def list_posts(self):
        return self.posts
