class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:

        people = sorted(people)

        l = 0
        r = len(people) - 1
        res = 0

        while l <= r:
            while people[r] >= limit and r >= 0:
                r-=1
                res += 1
            if r < 0:
                return res
            if people[l] + people[r] <= limit:
                l+=1
                r-=1
                res += 1
            else:
                r -= 1
                res += 1
        return res
        