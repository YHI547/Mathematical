import math

class Delta():
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        
    def delta_x(self):
        if self.a == 0:
            return "[!] a must not be 0"
        self.my_delta = math.pow(self.b, 2) - 4 * self.a * self.c
        print(f"DELTA : {self.my_delta}")
        
        if self.my_delta > 0:
            x1_0 = -self.b + math.sqrt(self.my_delta)
            x1_1 =  2 * self.a 
            self.x1 = x1_0 / x1_1
            
            x2_0 = -self.b - math.sqrt(self.my_delta)
            x2_1 =  2 * self.a 
            self.x2 = x2_0 / x2_1
                      
            return f"x1 : {self.x1}\nx2 : {self.x2}"
            
        elif self.my_delta == 0 :
            X1_0 = -self.b
            X1_1 =  2 * self.a
            self.X = X1_0 / X1_1
            
            return f"X : {self.X}"
            
        elif self.my_delta < 0:
            return f"Delta({self.my_delta}) has no rel roots and is negative."
        
        else:
            return "[!] Invalid"