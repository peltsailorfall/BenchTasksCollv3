# Video Trimmer Task
# Implemented task from haoze branch

class VideoTrimmer:
    def __init__(self):
        self.clips = []
    
    def trim(self, video, start, end):
        self.clips.append({'video': video, 'start': start, 'end': end})
    
    def get_clips(self):
        return self.clips
