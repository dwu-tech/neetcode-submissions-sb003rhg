class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        heap = []
        
        heap.append((0,(0,0)))

        maxTime = grid[0][0]

        dirs = [[0,1],[1,0],[-1,0],[0,-1]]
        visited = set()
        while heap:
            cur = heapq.heappop(heap)
            if cur[1] in visited:
                continue
            visited.add(cur[1])


            # max time in the path
            maxTime = max(cur[0],maxTime)
            if(cur[1][0] == (len(grid) - 1) and cur[1][1] == (len(grid[0]) - 1)):
                return maxTime

            for dr,dc in dirs:
                newR,newC = dr+cur[1][0], dc+cur[1][1]
                if newR >= 0 and newC >= 0 and newR < len(grid) and newC < len(grid) and grid[newR][newC] not in visited:
                    heapq.heappush(heap,(grid[newR][newC],(newR,newC)))
        return maxTime
                

        