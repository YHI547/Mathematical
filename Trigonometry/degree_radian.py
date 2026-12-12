import math

class Degree_radian():
    def __init__(self, x):
        self.x = x
    
    def degree(self):
        return f"rad : {self.x * math.pi / 180 }"
    def radian(self):
        return f"degree : {self.x * 180 / math.pi}"
    