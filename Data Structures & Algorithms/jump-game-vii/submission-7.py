class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # i can reach index j if 
        #

        cache = {}
        farthest = 0
        def dfs(curIndex):
            nonlocal farthest
            if curIndex >= len(s) or s[curIndex] == "1":
                return False

            # we have jumped to that position s, base case
            if curIndex == len(s) - 1:
                return True
            # after s or we are at 1, we can't jump
            
            if curIndex in cache:
                return cache[curIndex]


            # we can now jump as this part means we are at 0, 
            # we are at 0 and 
            # if we are not at s, check if we can fulfill the following conditions
            #
            start = max(curIndex + minJump, farthest)
            farthest = max(curIndex+maxJump, farthest)
            
            res = False
            for i in range(start, curIndex+maxJump+1):
                #we jump from each position
                if dfs(i):
                    res = True
                    break
            
            cache[curIndex] = res
            return res
        return dfs(0)

        