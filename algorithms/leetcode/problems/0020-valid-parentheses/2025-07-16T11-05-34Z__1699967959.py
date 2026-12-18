class Solution:
    def isValid(self, s: str) -> bool:
        def rules(stack):
            if len(stack) > 1:
                if stack[len(stack) - 1] == ')' and stack[len(stack) - 2] == '(':
                    return True
                if stack[len(stack) - 1] == '}' and stack[len(stack) - 2] == '{':
                    return True
                if stack[len(stack) - 1] == ']' and stack[len(stack) - 2] == '[':
                    return True
            return False
        stack = []
        for c in s:
            stack.append(c)
            while rules(stack):
                stack.pop()
                stack.pop()
        return True if stack == [] else False
