class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        #min eating speed is 1, 
        # max eating speed is max(piles)

        l = 1
        r = max(piles)

        while l <= r:
            cur = (l+r) // 2
            hours = 0

            #try eating at cur speed
            for i in range(len(piles)):
                hours += math.ceil(float(piles[i])/cur)
            if hours <= h:
                r = cur - 1
                res = cur
            else:
                l = cur+1
        return res