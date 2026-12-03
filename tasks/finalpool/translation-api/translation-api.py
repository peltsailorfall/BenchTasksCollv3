# Translation API Task
# Implemented task from junxian_dev branch

class TranslationAPI:
    def __init__(self):
        self.translations = []
    
    def translate(self, text, target_lang):
        self.translations.append({'text': text, 'lang': target_lang})
    
    def get_translations(self):
        return self.translations
