class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:


        dp = [0] * (target+1)
        dp[target] = 1
        for i in range(target-1, -1, -1):
            for j in range(len(nums)):
                if nums[j] + i <= target:
                    dp[i] += dp[i+nums[j]]
        return dp[0]

        