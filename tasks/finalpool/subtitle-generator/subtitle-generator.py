# Subtitle Generator Task
# Implemented task from haoze branch

class SubtitleGenerator:
    def __init__(self):
        self.subtitles = []
    
    def generate(self, video):
        self.subtitles.append(video)
    
    def get_subtitles(self):
        return self.subtitles
