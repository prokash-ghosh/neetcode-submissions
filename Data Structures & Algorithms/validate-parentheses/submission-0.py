class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {
                    ")": "(",
                    "]": "[",
                    "}": "{"
                }
        for i in s:
            if i in ["(","{","["]:
                stack.append(i)
            elif i in [")","}","]"]:
                if len(stack)==0:
                    return False
                elif stack[-1]==mapping[i]:
                    stack.pop()
                else:
                    return False
        return len(stack)==0
        
