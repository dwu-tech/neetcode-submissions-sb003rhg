class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        # one row counts the curSum,
        # the other row counts the index
        
        # target = 2
        # nums = [2 2 2]
        # dp = [ 0 0]
        #.     [ 0 0 ]
        #      [ 0 0]
        # idea : initialize dp array, go backwards dp[i] = dp[i]
        dp = [collections.defaultdict(int) for i in range(len(nums)+1)]

        dp[0][0] = 1

        for i in range(0,len(nums)):
            for curTotal,count in dp[i].items():
                dp[i+1][curTotal+nums[i]] += count
                dp[i+1][curTotal-nums[i]] += count
        return dp[len(nums)][target]

        """
        finalRes = 0
        cache = {}
        def dfs(i,curSum):
            if (i,curSum) in cache:
                return cache[(i,curSum)]
            if i >= len(nums):
                if curSum == target:
                    return 1
                else:
                    return 0
            cur = dfs(i+1, curSum + nums[i]) + dfs(i+1,curSum - nums[i])
            cache[(i,curSum)] = cur
            return cur

        return dfs(0,0)
        """
            
        