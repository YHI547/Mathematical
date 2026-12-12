class Rectangle():
    def __init__(self, l, w):
        self.l = l
        self.w = w
    
    def rectangle(self):
        if self.l >= 0 and self.w >= 0:
            return f"Area : {self.l * self.w}\nPerimeter : {2 * (self.l + self.w)}"
        else:
            return "[!] Invalid"
        