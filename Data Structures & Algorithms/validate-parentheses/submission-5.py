class Solution:
    def isValid(self, s: str) -> bool:
        validator = []
        
        for paranthesis in s:
            
            if len(validator) == 0:
                if(paranthesis != ')' and paranthesis != ']' and paranthesis != '}'):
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
                        
        if len(validator) == 0:
            return True;
        else:
            return False;
            
        