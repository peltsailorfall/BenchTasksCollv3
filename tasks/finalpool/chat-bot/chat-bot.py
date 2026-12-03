# Chat Bot Task
# Implemented task from lv branch

class ChatBot:
    def __init__(self):
        self.messages = []
    
    def send_message(self, message):
        self.messages.append(message)
    
    def get_messages(self):
        return self.messages
