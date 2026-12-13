
import math


class Sincostancot:
    def __init__(self, name, x, quadrant=1):
        self.name = name.lower()
        self.x = float(x)
        self.quadrant = quadrant

    def scat(self):

        if self.quadrant not in (1, 2, 3, 4):
            return "[!] Invalid quadrant"

        if self.name not in ("sin", "cos", "tan", "cot"):
            return "[!] Invalid => sin, cos, tan, cot"

        if not math.isfinite(self.x):
            return "[!] Input must be finite"

        if abs(self.x) > 1 and self.name in ("sin", "cos"):
            return "[!] For sin and cos, x must be between -1 and 1"

        if self.name == "sin":
            sin_x = abs(self.x)
            cos_x = math.sqrt(max(0, 1 - sin_x ** 2))

        elif self.name == "cos":
            cos_x = abs(self.x)
            sin_x = math.sqrt(max(0, 1 - cos_x ** 2))

        elif self.name == "tan":
            tan_x = abs(self.x)
            cos_x = 1 / math.sqrt(1 + tan_x ** 2)
            sin_x = tan_x * cos_x

        else:
            cot_x = abs(self.x)
            sin_x = 1 / math.sqrt(1 + cot_x ** 2)
            cos_x = cot_x * sin_x

        sin_sign = {
            1: 1, 2: 1,
            3: -1, 4: -1
        }[self.quadrant]

        cos_sign = {
            1: 1, 2: -1,
            3: -1, 4: 1
        }[self.quadrant]

        sin_x *= sin_sign
        cos_x *= cos_sign

        tan_x = (
            sin_x / cos_x
            if cos_x != 0 else None
        )

        cot_x = (
            cos_x / sin_x
            if sin_x != 0 else None
        )

        return {
            "sin": sin_x,
            "cos": cos_x,
            "tan": tan_x,
            "cot": cot_x
        }
