class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        
        cache = {}
        def dfs(p1,p2,p3):
            if(p1,p2) in cache:
                return cache[(p1,p2)]
            if p3 == len(s3):
                if p1 == len(s1) and p2 == len(s2):
                    return True
                else:
                    return False
            res = False
            if p1 < len(s1) and s1[p1] == s3[p3]:
                res = res or dfs(p1+1,p2,p3+1)
            if p2 < len(s2) and s2[p2] == s3[p3]:
                res = res or dfs(p1,p2+1,p3+1)
            cache[(p1,p2)] = res
            return res
        return dfs(0,0,0)