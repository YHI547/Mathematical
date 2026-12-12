class Factorial():
    def __init__(self, n):
        self.n = n
    def factor(self):
        if self.n < 0:
            return "[!] n must be non-negative"
        result = 1
        for i in range(1, self.n + 1):
            result *= i
        return f"factorial {self.n} : {result}"
        