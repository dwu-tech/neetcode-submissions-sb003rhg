class Solution:
    def isValid(self, s: str) -> bool:
        def isOpen(char):
            if char == "(" or char == "{" or char == "[":
                return True
            else:
                return False

        def isMatch(char, top):
            if (top == "{" and char == "}") or (top == "(" and char == ")") or (top == "[" and char == "]"):
                return True
            else:
                return False

        # stack data structure
        # if open:  add to our stack
        # if closed: check top of stack, if match, then pop

        stack = []

        for char in s:
            if isOpen(char):
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                top = stack.pop()
                if isMatch(char, top):
                    continue
                else:
                    return False
        if len(stack) == 0:
            return True
        else:
            return False