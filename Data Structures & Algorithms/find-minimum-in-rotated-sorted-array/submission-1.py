class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1


        # 4 5 6 7 0 1 2 3
        # mid = 7, want to search right cause 
        # 0 1 2 3

        while l < r:
            mid = (l+r) // 2

            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid

        return nums[l]
        