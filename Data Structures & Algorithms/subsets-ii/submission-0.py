class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        resSet = set()
        cur = []

        nums= sorted(nums)


        def dfs(index):
            if index == len(nums):
                copy = cur.copy()
                if tuple(copy) not in resSet:
                    res.append(copy)
                    resSet.add(tuple(copy))
                return
            
            cur.append(nums[index])
            dfs(index+1)
            cur.pop()
            while index < len(nums) - 1 and nums[index] == nums[index] + 1:
                index += 1
            dfs(index+1)
        dfs(0)
        return list(res)

