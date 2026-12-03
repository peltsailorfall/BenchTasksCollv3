# Asset Optimizer Task
# Implemented task from yuxuan-dev branch

class AssetOptimizer:
    def __init__(self):
        self.assets = []
    
    def add_asset(self, asset):
        self.assets.append(asset)
    
    def optimize(self):
        return sorted(self.assets)
