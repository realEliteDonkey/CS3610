
class Client:
    def __init__(self, name: str):
        self.name = name
        self.items = None
        
    def receive(self, list_items):
        self.items = list_items