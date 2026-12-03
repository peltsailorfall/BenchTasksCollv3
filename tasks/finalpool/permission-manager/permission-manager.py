# Permission Manager Task
# Implemented task from yuzhen-dev branch

class PermissionManager:
    def __init__(self):
        self.permissions = []
    
    def grant(self, permission):
        self.permissions.append(permission)
    
    def list_permissions(self):
        return self.permissions
