import math
import sys 
import time

class Percentage():
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def percent(self):
        if self.y == 0:
            return "[!] a must not be 0"
        return f"Percentage : {self.x/self.y*100}%"