class Calculator():
    def __init__(self, a, b, char):
        self.a = a
        self.b = b
        self.char = char.strip()
    def calculate(self):
        if self.char == '+':
            return f'Addition = {self.a + self.b}'
        elif self.char == '-':
            return f"Subtraction = {self.a - self.b}"
        elif self.char == '*':
            return f"Multiplication = {self.a * self.b}"
        elif self.char == '/':
            if self.b == 0:
                return "[!] float division by zero (b != 0)"
            return f"Division = {self.a / self.b}"
        elif self.char == '**' or self.char == '^':
            return f"Power : {self.a ** self.b}"
        else:
            return '[!] Invalid'