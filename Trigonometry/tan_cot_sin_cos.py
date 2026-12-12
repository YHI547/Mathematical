import math 

class Sincostancot():
    def __init__(self, name, x,quadrant=1):
        self.name = name
        self.x = x
        self.quadrant = quadrant
    
    def scat(self):
        name = self.name.lower()
        
        if name == 'sin':
            sin_x = abs(self.x)
            cos_x = math.sqrt(1 - sin_x ** 2)
            
        elif name == 'cos':
            cos_x = abs(self.x)
            sin_x = math.sqrt(1 - cos_x ** 2)
            
        elif name == 'tan':
            tan_x = abs(self.x)
            cos_x = 1 / math.sqrt(1 + tan_x ** 2)
            sin_x = tan_x * cos_x
        
        elif name == 'cot':
            cot_x = abs(self.x)
            sin_x = 1 / math.sqrt(1 + cot_x ** 2)
            cos_x = cot_x * sin_x
        else:
            return "[!] Invalid => sin , cos , tan , cot"
        
        sin_sign = {1: +1, 2: +1, 3: -1, 4: -1}[self.quadrant]
        cos_sign = {1: +1, 2: -1, 3: -1, 4: +1}[self.quadrant]
        sin_x *= sin_sign
        cos_x *= cos_sign
        
        tan_x = sin_x / cos_x if cos_x != 0 else float('inf')
        cot_x = cos_x / sin_x if sin_x != 0 else float('inf')
        
        return {
            'sin' : sin_x,
            'cos' : cos_x,
            'tan' : tan_x,
            'cot' : cot_x
        }
        
        
