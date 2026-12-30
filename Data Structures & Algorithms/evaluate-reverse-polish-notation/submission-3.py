class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        values = []
        
        for i in tokens:
            if i.isdigit():
                values.append(i)
            elif i[1:].isdigit():
                 values.append(i)
            else:
                lastValue = int(values.pop())
                match i:
                    case "+":
                        prevLastValue = int(values.pop());
                        res = prevLastValue + lastValue;
                        values.append(res)
                    case "-":
                        prevLastValue = int(values.pop());
                        res = prevLastValue - lastValue;
                        values.append(res)
                    case "*":
                        prevLastValue = int(values.pop());
                        res = prevLastValue * lastValue;
                        values.append(res)
                    case "/":
                        prevLastValue = int(values.pop());
                        res = int(prevLastValue / lastValue);
                        values.append(res)
        
        return int(values[-1])


        