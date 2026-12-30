class MinStack:

    def __init__(self):
        self.stack = []
        self.minValue = [];

    def push(self, val: int) -> None:
        self.stack.append(val);
        if not self.minValue:
            self.minValue.append(val)
        else:
            self.minValue.append(min(val, self.minValue[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.minValue.pop()

    def top(self) -> int:
        topValue = self.stack[-1];
        return topValue;

    def getMin(self) -> int:
        return self.minValue[-1];
        
