# File Manager Task
# Implemented task from ruige branch

class FileManager:
    def __init__(self):
        self.files = []
    
    def add_file(self, filename):
        self.files.append(filename)
    
    def list_files(self):
        return self.files
