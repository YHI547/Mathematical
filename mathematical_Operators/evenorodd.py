class Evenodd():
    def __init__(self, n):
        self.n = n
    def evenorodd(self):
        x = self.n % 10
        if x % 2 == 0:
            return "Even"
        else:
            return "Odd"
            