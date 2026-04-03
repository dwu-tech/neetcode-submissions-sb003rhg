class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # base case only one baloon, we get that number of coins (last balloon)
        # for a subproblem lets say we have 
        # 3 1 5 8, and we say lets pop number 5 last, we know it will give left * 5 * right, 
        # going backwards if we look at the prev subarray, 2nd last 3 1 and 8, we know that 5 is the 
        # result of the base case so going one out from that, 5 will be the result of that base problem

        nums  = [1] + nums + [1]
        dp = {}

        def dfs(l,r):
            nonlocal dp
            if l > r:
                return 0
            if (l,r) in dp:
                return dp[(l,r)]
            
            dp[(l,r)] = 0
            for i in range(l, r+1):
                coins = nums[i] * nums[r+1] * nums[l-1]
                coins += dfs(l,i-1) + dfs(i + 1, r)
                dp[(l,r)] = max(dp[(l,r)], coins)
            return dp[(l,r)]

        return dfs(1, len(nums) - 2)