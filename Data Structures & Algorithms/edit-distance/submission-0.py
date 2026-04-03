class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        cache = {}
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
                


            
        