class Solution:
    def isValid(self, s: str) -> bool:
        validator = []
        
        for paranthesis in s:
            
            if len(validator) == 0:
                if(paranthesis not in ')]}'):
                    validator.append(paranthesis)
                else:
                    return False;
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
                        
        return not validator
            
        