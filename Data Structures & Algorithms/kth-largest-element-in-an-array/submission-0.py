class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        # 1 2 3 4 5
        # pop len(nums) - k times, 
        # kth largest wil be at the bottom


        heapq.heapify(nums)

        for i in range(len(nums) - k):
            heapq.heappop(nums)
        return nums[0]