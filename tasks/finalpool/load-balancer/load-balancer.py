# Load Balancer Task
# Implemented task from zhaochen branch

class LoadBalancer:
    def __init__(self):
        self.servers = []
        self.index = 0
    
    def add_server(self, server):
        self.servers.append(server)
    
    def get_next_server(self):
        if not self.servers:
            return None
        server = self.servers[self.index % len(self.servers)]
        self.index += 1
        return server
