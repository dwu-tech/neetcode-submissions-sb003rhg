class Solution:
    def maxSubArray(self, nums: List[int]) -> int:


        # basically we always want to be above 0
        # or we can just exlcude that group of subarray

        cur = 0
        maxSum = nums[0]
        for i in range(len(nums)):
            cur += nums[i]
            # drop the history of the previous sub array
            maxSum = max(cur,maxSum)
            if cur < 0:
                cur = 0

        return maxSum
        