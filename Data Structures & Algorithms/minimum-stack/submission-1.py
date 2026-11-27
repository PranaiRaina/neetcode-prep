import math
class MinStack:

    def __init__(self):
        self.stack = []
        self.count = 0
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.count+=1
        if self.minstack:
            val = min(val, self.minstack[-1])
        self.minstack.append(val)

    def pop(self) -> None:
        self.count -=1
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[self.count-1]

    def getMin(self) -> int:
        return self.minstack[-1]
        
