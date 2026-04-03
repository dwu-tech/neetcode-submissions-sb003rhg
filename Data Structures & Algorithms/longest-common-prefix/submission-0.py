class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        
        shortestLen = float("inf")
        shortest = ""

        for s in strs:
            if len(s) < shortestLen:
                shortest = s
                shortestLen = len(s)
        
        prefix = ""


        for i in range(len(shortest)):
            for j in range(len(strs)):
                if strs[j][i] != shortest[i]:
                    return prefix
            prefix += shortest[i]
        return prefix

        