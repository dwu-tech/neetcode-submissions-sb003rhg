class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        #include exclude, if "." then
        # treat it as a match
        #  if we see a star, continuosly match on previous
        # treat it as continuous extension


        # if we have match, we shift our s and p pointers
        # aa .a, -> shift pointers
        # a a -> shift 
        # if we get to the end of s, we can return true


        cache = {}
        def dfs(sIndex,pIndex):
            if pIndex == len(p):
                return sIndex == len(s)
            if (sIndex,pIndex) in cache:
                return cache[(sIndex,pIndex)]
            
            res = False
            match = False
            if sIndex < len(s) and (s[sIndex] == p[pIndex] or p[pIndex] == "."):
                match = True
            if pIndex + 1 < len(p) and p[pIndex+1] == "*":
                if match:
                    res = dfs(sIndex,pIndex+2) or dfs(sIndex+1,pIndex)
                else:
                    res = dfs(sIndex,pIndex+2)
            else:
                if match:
                    res = dfs(sIndex+1,pIndex+1)
            cache[(sIndex,pIndex)] = res
            return res
        return dfs(0,0)
            


        