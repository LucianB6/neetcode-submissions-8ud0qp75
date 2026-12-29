class Solution:
    def isValid(self, s: str) -> bool:
        validator = []
        
        for paranthesis in s:
            if len(validator) == 0:
                validator.append(paranthesis)
            elif (validator[-1] == '(' and paranthesis == ')'):
                validator.pop()
            elif (validator[-1] == '[' and paranthesis == ']'):
                validator.pop()
            elif (validator[-1] == '{' and paranthesis == '}'):
                validator.pop()
            else:
                validator.append(paranthesis)
        if len(validator) == 0:
            return True;
        else:
            return False;
            
        