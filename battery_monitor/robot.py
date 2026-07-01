from battery import Battery

class Robot:
    def __init__(self, name):
        self.name = name
        self.battery = Battery(100)

    def report(self):
        print(f"{self.name}'s battery status: {self.battery.status()}")
        
