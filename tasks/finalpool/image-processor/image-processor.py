# Image Processor Task
# Implemented task from wenshuo-dev branch

class ImageProcessor:
    def __init__(self):
        self.images = []
    
    def process(self, image):
        self.images.append(image)
    
    def get_images(self):
        return self.images
