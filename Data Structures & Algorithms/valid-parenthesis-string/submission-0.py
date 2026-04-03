class Solution:
    def checkValidString(self, s: str) -> bool:

        # two stacks, track index of ( and *

        pStack = []
        starStack = []

        for i in range(len(s)):
            if s[i] == "(":
                pStack.append(i)

            elif s[i] == ")":
                # Try to take from pStack
                if len(pStack) > 0:
                    pStack.pop()
                elif len(starStack) > 0:
                    starStack.pop()
                else:
                    return False

            else:
                starStack.append(i)
        
        while len(pStack) > 0:
            if len(starStack) > 0 and starStack[-1] > pStack[-1]:
                pStack.pop()
                starStack.pop()
            else:
                return False
        return True



        