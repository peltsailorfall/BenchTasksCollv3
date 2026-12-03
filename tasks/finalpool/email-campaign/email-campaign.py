# Email Campaign Task
# Implemented task from lueyang-dev branch

class EmailCampaign:
    def __init__(self):
        self.campaigns = []
    
    def create_campaign(self, campaign):
        self.campaigns.append(campaign)
    
    def list_campaigns(self):
        return self.campaigns
