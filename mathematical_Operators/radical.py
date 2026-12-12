import math

class Radical():
    def __init__(self, x):
        self.x = x
    def radical(self):
        if self.x >= 0:
            return f"Radical : {math.sqrt(self.x)}"
        else:
            return "[!] Invalid"
        
    