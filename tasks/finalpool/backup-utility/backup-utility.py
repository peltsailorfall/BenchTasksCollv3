# Backup Utility Task
# Implemented task from xiaochen_dev branch

class BackupUtility:
    def __init__(self):
        self.backups = []
    
    def create_backup(self, data):
        self.backups.append(data)
    
    def list_backups(self):
        return self.backups
