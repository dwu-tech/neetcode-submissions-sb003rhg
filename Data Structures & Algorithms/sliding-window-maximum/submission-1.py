class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        q = collections.deque()
        res = []



        l = 0
        # [1,3,1,2,0,5]
        # k = 3
        # q = []
        # q = [0]
        # q = [1] l = 0, r = 1
        # q = [1 2] l = 0 r = 2 res = [3]
        # q = [1 3] l = 1 r = 3  res = [3 3]
        # q = [1 3 4] -> pop q = [3 4] l = 2, r = 4, res = [3 3 2] 
        for r in range(len(nums)):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            
            if q[0] < l:
                q.popleft()
            if r >= k - 1:
                res.append(nums[q[0]])
                l += 1
                
        return res

            
            
            
        