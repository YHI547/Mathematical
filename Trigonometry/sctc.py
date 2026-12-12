class M():
    def __init__(self, x):
        self.x = x
    
    def sctc(self):
        if self.x == 'sin':
            return "0 : 0 , 30 or Pi/6 : 1/2 , 45 or Pi/4 : √2/2 , 60 or Pi/3 : √3/2 , 90 or Pi/2 : 1 , 180 or Pi : 0 , 270 or 3Pi/2 : -1 , 360 or 2Pi : 0"
        elif self.x == 'cos':
            return "0 : 1 , 30 or Pi/6 : √3/2 , 45 or Pi/4 : √2/2 , 60 or Pi/3 : 1/2 , 90 or Pi/2 : 0 , 180 or Pi : -1 , 270 or 3Pi/2 : 0 , 360 or 2Pi : 1"
        elif self.x == 'tan':
            return "0 : 0 , 30 or Pi/6 : √3/3 , 45 or Pi/4 : 1 , 60 or Pi/3 : √3 , 90 or pi/2 : + , 180 or Pi : 0 , 270 or 3Pi/2 : + , 360 or 2Pi : 0"
        elif self.x == 'cot':
            return "0 : + , 30 or Pi/6 : √3 , 45 or Pi/4 : 1 , 60 or Pi/3 : √3/3 , 90 or Pi/2 : 0 , 180 or Pi : + , 270 or 3Pi/2 : 0 , 360 or 2pi : +"
        else:
            return "[!] Invalid"
        