class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # decision tree, do we want to include or exclude the character
        # Exclude , increase our s pointer, keep our t pointer the same
        # inlcude, increase both pointers
        # base case one is the pointer at s doesn't match t return 0, 
        # base case is if s and t are both len(s) and len(t) respectively
        # return 1, 1 distinct subsequence at that 


        #recursive 
        # TODO:bottom up if we have time


        # 2d matrix, representing poistion on s, position on t respectively
        # rabb ra
        # _ _ 1
        # _ _ 1
        # _ _ 1
        # _ _ 1
        # _ _ 1


        dp = [[0]*(len(t)+1) for i in range(len(s)+1)]

        for i in range(len(s) + 1):
            dp[i][len(t)] = 1

        
        for i in range(len(s) - 1, -1, -1):
            for j in range(len(t) -1, -1 ,-1):
                #If the characters match
                res = 0
                if s[i] == t[j]:
                    res += dp[i+1][j+1]  
                res += dp[i+1][j]
                dp[i][j] = res
        return dp[0][0]

        
        



        """
        cache = {}
        def dfs(sIndex,tIndex):
            if tIndex == len(t):
                return 1
            if sIndex == len(s):
                return 0
            if (sIndex,tIndex) in cache:
                return cache[(sIndex,tIndex)]
            
            res = 0
            if s[sIndex] != t[tIndex]:
                res += dfs(sIndex+1, tIndex)
            else:
                res = dfs(sIndex + 1, tIndex+1) + dfs(sIndex+1, tIndex)
            cache[sIndex,tIndex] = res
            return res
        return dfs(0,0)
        """