# A balanced delimiter starts with an opening character ((, [, {), ends with a matching closing 
# character (), ], } respectively), and has only other matching delimiters in between. A balanced 
# delimiter may contain any number of balanced delimiters.
# Examples
# The following are examples of balanced delimiter strings:
# ()[]{}
# ([{}])
# ([]{})
# The following are examples of invalid strings:
# ([)]
# ([]
# [])
# ([})
# Input is provided as a single string. Your output should be True or False according to whether 
# the string is balanced. For example:
# Input:
# ([{}])
# Output:
# True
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
print(obj.isValid("([{}])"))