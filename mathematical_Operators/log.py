import math

class Log():
    def __init__(self, x, z):
        self.x = x
        self.z = z
        
    def logs(self):
        if self.x > 0 and self.z > 0 and self.z != 1:
            return math.log(self.x, self.z)
        else:
            return "[!] Invalid"
        