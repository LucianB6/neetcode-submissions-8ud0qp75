class Solution:
    def isValid(self, s: str) -> bool:
        validator = []
        
        for paranthesis in s:
            
            if len(validator) == 0:
                validator.append(paranthesis)
            elif paranthesis == ')':
                if validator[-1] == '(':
                    validator.pop()
                else:
                    return False;
            elif paranthesis == ']':
                if validator[-1] == '[':
                    validator.pop()
                else:
                    return False;
            elif paranthesis == '}':
                if validator[-1] == '{':
                    validator.pop()
                else:
                    return False;
            else:
                validator.append(paranthesis)
                        
        if len(validator) == 0:
            return True;
        else:
            return False;
            
        