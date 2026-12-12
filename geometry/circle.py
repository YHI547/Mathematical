class Circle():
    def __init__ (self, r):
        self.r = r
    
    def circle(self):
        Pi = 3.14159
        if self.r >= 0:
            return f"Area : {Pi * self.r ** 2}\nPerimeter : {2 * Pi * self.r}\nDiameter : {2 * self.r}"
        else:
            return "[!] Invalid"