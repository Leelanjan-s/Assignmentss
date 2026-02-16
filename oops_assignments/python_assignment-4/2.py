# 2) Write a Python class to find validity of a string of parentheses, '(', ')', '{', '}', '[' and ']. These 
# brackets must be close in the correct order, for example "()" and "()[]{}" are valid but "[)", "({[)]" 
# and "{{{" are invalid. 
class validity:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}
        for char in s:
            if char in mapping:
                top_element = stack.pop() if stack else '#'
                if mapping[char] != top_element:
                    return False
            else:
                stack.append(char)
        return not stack
obj = validity()
print(obj.isValid("()"))
print(obj.isValid("()[]{}"))
print(obj.isValid("[)"))
print(obj.isValid("({[)]"))
print(obj.isValid("{{{"))
