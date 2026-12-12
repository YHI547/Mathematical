class Linear_equation():
    def __init__(self, a, b, c):
        
        self.a = a
        self.b = b
        self.c = c
        
        
    def lieq(self):
        if self.a != 0:
            x = (self.c - self.b) / self.a
            return f"x : {x}"
        else:
            return "[!] Invalid"
        