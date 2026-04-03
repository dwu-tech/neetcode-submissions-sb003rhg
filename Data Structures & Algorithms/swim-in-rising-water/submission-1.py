class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # find the path with the smallest max?
        # each node should contain smallest max to get to that point
        # for position 8, look at the two neighbors
        # up down left right, find the path with the smallest max

        heap = []

        heapq.heapify(heap)
        heapq.heappush(heap,(grid[0][0],0,0))
        visited = set()
        
        dirs = [[0,1],[1,0],[-1,0],[0,-1]]
        while heap:
            curMax, r,c = heapq.heappop(heap)
            if (r,c) in visited:
                continue
            if r == len(grid) - 1 and c == len(grid[0]) - 1:
                return curMax

            visited.add((r,c))
            for dr,dc in dirs:
                newR,newC = dr+r,dc+c
                if newR < len(grid) and newC < len(grid[0]) and newR >= 0 and newC >= 0:
                    heapq.heappush(heap,(max(grid[newR][newC],curMax),newR,newC))
        



        