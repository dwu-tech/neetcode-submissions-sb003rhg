class Solution:
    def minDistance(self, word1: str, word2: str) -> int:


        dp = [[float("inf")] * (len(word2)+1) for i in range(len(word1)+1)]


        for j in range(len(word2)+1):
            dp[len(word1)][j] = len(word2) - j
        for i in range(len(word1) + 1):
            dp[i][len(word2)] = len(word1) - i
        
        for i in range(len(word1) - 1, -1, -1):
            for j in range(len(word2) - 1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i+1][j+1]
                else:
                    dp[i][j] = min(dp[i+1][j], dp[i][j+1], dp[i+1][j+1]) + 1
        return dp[0][0]
        """
        def dfs(p1,p2):
            if p1 == len(word1) and p2 == len(word2):
                return 0
            elif p1 == len(word1):
                return len(word2) - p2
            elif p2 == len(word2):
                return len(word1) - p1
            if (p1,p2) in cache:
                return cache[(p1,p2)]

            if word1[p1] == word2[p2]:
                return dfs(p1+1,p2+1)
            else:
                insert = dfs(p1,p2+1) + 1
                delete = dfs(p1+1,p2) + 1
                replace = dfs(p1+1,p2+1) + 1
                res = min(insert,delete,replace)
                cache[(p1,p2)] = res
                return res
        return dfs(0,0)
        """
                


            
        