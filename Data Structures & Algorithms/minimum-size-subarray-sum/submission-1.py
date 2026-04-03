class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        # given target 10 obviously bruter look at each sub array
        # of len 1, len2, so on and so forth
        #can we reduce by two pointer larger to smaller?
        

        l = 0 
        r = len(nums) - 1

        total = sum(nums)

        l = 0
        curSum = 0
        minLen = float("inf")
        for r in range(len(nums)):
            curSum += nums[r]
            while curSum >= target:
                minLen = min(r-l+1, minLen)
                curSum -= nums[l]
                l += 1
        if minLen == float("inf"):
            return 0
        else:
            return minLen
            
        