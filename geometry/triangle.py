import math

class Triangle():
    def __init__(self, a, b, c):
        self.a = a 
        self.b = b 
        self.c = c
    
    def triangle(self):
        if self.a <= 0 or self.b <= 0 or self.c <= 0:
            return "[!] Invalid"
        
        elif self.a + self.b > self.c and self.a + self.c > self.b and self.b + self.c > self.a:
            p = self.a + self.b + self.c 
            s = p / 2
            return f"Area : {math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))}\nPerimeter : {p}\nsemi perimeter : {s} "
        else :
            return "[!] Invalid"
