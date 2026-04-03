class Solution:
    def countSubstrings(self, s: str) -> int:
        # even case and odd case
        # 2 pointer approach, left and right at same value for odd,
        # left and right next to each other for even length


        res = 0
        
        for i in range(len(s)):
            left = i
            right = i

            while left >= 0 and right <= len(s) - 1 and s[left] == s[right]:
                res += 1
                left -= 1 
                right += 1

            left = i
            right = i+1
            while left >= 0 and right <= len(s) -1 and s[left] == s[right]:
                res += 1
                left -= 1 
                right += 1
        return res


        



        
        