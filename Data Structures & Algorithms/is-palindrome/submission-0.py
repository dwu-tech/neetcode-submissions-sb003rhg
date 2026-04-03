class Solution:
    def isPalindrome(self, s: str) -> bool:
        newS = ""
        for c in s:
            if c.isalnum():
                newS += c.lower()

        l = 0
        r = len(newS) - 1
        s = newS

        

        while l < r:
            if s[l] != s[r]:
                print()
                return False
            l += 1
            r -= 1
        return True
        