class Battery:
    def __init__(self, level):
        self.level = level
    
    def status(self):
        if self.level > 50:
            return "Healthy"
        else:
            return "Low"