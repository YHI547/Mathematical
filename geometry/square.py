
class Square():
    def __init__(self, a):
        self.a = a
    
    def square_a_p(self):
        if self.a >= 0:
            return f"Area : {self.a ** 2}\nPerimeter : {4 * self.a}"
        else:
            return "[!] Invalid"