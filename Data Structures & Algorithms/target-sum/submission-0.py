class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        finalRes = 0
        cache = {}
        def dfs(i,curSum):
            if (i,curSum) in cache:
                return cache[(i,curSum)]
            nonlocal finalRes
            if i >= len(nums):
                if curSum == target:
                    return 1
                else:
                    return 0
            cur = dfs(i+1, curSum + nums[i]) + dfs(i+1,curSum - nums[i])
            cache[(i,curSum)] = cur
            return cur

        return dfs(0,0)
            
        