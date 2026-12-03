# Deployment Tool Task
# Implemented task from xiaochen_dev branch

class DeploymentTool:
    def __init__(self):
        self.deployments = []
    
    def deploy(self, app):
        self.deployments.append(app)
    
    def list_deployments(self):
        return self.deployments
