class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:

        if sum(nums)%k != 0:
            return False
        
        target = sum(nums) // k

        used = [False] * len(nums)

        def dfs(i, k, curSum):
            if k == 0:
                return True
            if curSum == target:
                return dfs(0,k-1,0)
            if i >= len(nums):
                return False
            
            res = False
            for j in range(i,len(nums)):
                if used[j] or curSum + nums[j] > target:
                    continue
                else:
                    used[j] = True
                    res = res or dfs(j+1,k,curSum + nums[j])
                    used[j] = False
            return res
        return dfs(0,k,0)
            


        