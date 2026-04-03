class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        # heights, for each building in list,
        # ocean at the right side,
        # for current building, every building to right is hsorter

        # start at last hieght,
        # look traverse backwards, 
        # track the max height
        # 4 2 3 2 1
        # 1, maxHeight = -inf, maxHeight = max(cur, maxHeight)
        #k eep going backwards like that, 
        # if the current is greater than max Height, we can append it on the index

        # use a q, to append left
        q = collections.deque()

        curMax = float("-inf")
        for i in range(len(heights) - 1, -1, -1):
            if heights[i] > curMax:
                q.appendleft(i)
                curMax = heights[i]
        return list(q)
            

        