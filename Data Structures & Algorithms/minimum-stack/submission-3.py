import heapq

class MinStack:

    def __init__(self):
        self.s = []

    def push(self, val: int) -> None:
        minval = min(val, self.s[-1] if self.s else val)
        self.s.append(val)
        self.s.append(minval)

    def pop(self) -> None:
        self.s.pop()
        self.s.pop()

    def top(self) -> int:
        return self.s[-2]

    def getMin(self) -> int:
        return self.s[-1]
