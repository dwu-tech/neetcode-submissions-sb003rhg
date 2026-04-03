class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        # why don't we start at each treasure,
        # check up down left right, if its infinity set its value
        # if its not infinity, something else got to it previously
        # since its bfs we know that previous treasures are closer
        # so we can just terminate early and not add those nodes to the 
        # Queue

        q = collections.deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    # add the treasure as start of multi source bfs
                    q.append((i,j))
        print(q)

        distance = 0
        visited = set()
        while q:
            for i in range(len(q)):
                curRow,curCol = q.popleft()
                if grid[curRow][curCol] == 2147483647:
                    grid[curRow][curCol] = distance
                dirs = [[0,1],[1,0],[-1,0],[0,-1]]

                for r,c in dirs:
                    if (curRow+r < len(grid) and curRow+r >= 0 and curCol+c < len(grid[0]) and curCol+c >= 0):
                        if grid[curRow+r][curCol+c] == 2147483647:
                            q.append((curRow+r,curCol+c))
            distance += 1
        
                

        