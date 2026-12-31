class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temperatureStack = []
        output = [0] * len(temperatures) 
        for i in range(len(temperatures)):
            if not temperatureStack:
                temperatureStack.append([temperatures[i], i]);
            else:
                while temperatures[i] > temperatureStack[-1][0]:
                    output[temperatureStack[-1][1]] = i - temperatureStack[-1][1]
                    temperatureStack.pop()
                    if not temperatureStack:
                        break
                temperatureStack.append([temperatures[i], i]);
        return output
        