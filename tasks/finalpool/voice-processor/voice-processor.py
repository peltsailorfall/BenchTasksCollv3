# Voice Processor Task
# Implemented task from lv branch

class VoiceProcessor:
    def __init__(self):
        self.processed = []
    
    def process(self, audio):
        self.processed.append(audio)
    
    def get_processed(self):
        return self.processed
