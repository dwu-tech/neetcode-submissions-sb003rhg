class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(word):
            if not word: return False
            l = 0
            r = len(word) - 1
            while l < r and word[l] == word[r]:
                l += 1
                r -= 1
            if l >= r:
                return True
            else:
                return False
        # a a b c s f a s
        # a ab,   aa b, aab
        #a a b, a a b aab
        res = []
        subset = []
        def dfs(cur):
            if len(cur) == 0:
                res.append(subset.copy())
                return
            
            for i in range(0, len(cur)):
                print(cur[0:i+1], cur[i+1:])
                if isPalindrome(cur[0:i+1]):
                    subset.append(cur[0:i+1])
                    dfs(cur[i+1:])
                    subset.pop()
                    
                

        dfs(s)
        return res