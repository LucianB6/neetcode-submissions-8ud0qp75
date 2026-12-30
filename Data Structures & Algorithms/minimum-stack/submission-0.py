class MinStack:

    def __init__(self):
        self.stack = []
        self.minValue = [];

    def push(self, val: int) -> None:
        self.stack.append(val);
        self.minValue.append(val);
        self.minValue.sort();

    def pop(self) -> None:
        poppedValue = self.stack.pop()
        self.minValue.remove(poppedValue)

    def top(self) -> int:
        topValue = self.stack[-1];
        return topValue;

    def getMin(self) -> int:
        return self.minValue[0];
        
