class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # we want to get to 3 total numbers


        nums = sorted(nums)
        used = [False] * len(nums)
        cur = []
        res = []
        def dfs(count):
            if count == len(nums):
                res.append(cur.copy())
                return
            for i in range(len(nums)):
                
                if used[i]:
                    continue
                # if the current value == the previous value, 
                # and we did not use the previous value,
                # dont use this value, think
                # 2 1 1, we are at 2nd 1, we don't want to use first 1
                # cause it would be 2, (1st 1, 2nd 1) as well as 2,(2md 1, 1st 1)
                if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                    continue
                
                
                used[i] = True
                cur.append(nums[i])
                dfs(count + 1)
                cur.pop()
                used[i] = False
        dfs(0)
        return res
        