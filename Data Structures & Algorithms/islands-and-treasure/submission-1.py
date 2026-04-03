class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        # 2d matrix representing an island
        # for each land, fill it out with closest chest
        # 0 represents chest
        # 214.... represent land,
        # if we some water, -1, then we can't go over it

        # for each (r,c) in grid which is a chest
        # why don't we do bfs, multi source
        # bascially add each chest position to our queue
        # each level represents a distance away, 
        # so for a chest , look at the left right, top bottom
        #neighbors if they are in bounds also don't add any any water
        # to the queue cause we can't traverse those


        q = collections.deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i,j))
        
        # our q has positions of all chests

        distance = 0
        # 4 directions we can search
        dirs = [[0,1],[1,0],[-1,0],[0,-1]]
        while q:
            # for each level, start at the 0th level
            for i in range(len(q)):
                cur = q.popleft()
                # first check if the popped guy is land or not
                # should always be land except for the first iteration
                # no visisted set neeeded cause we are modifying grid in place
                if grid[cur[0]][cur[1]] == (2**31 - 1):
                    grid[cur[0]][cur[1]] = distance
                
                # then for the neighbors, add them on to the queue if valid

                for dr,dc in dirs:
                    newR, newC = cur[0] + dr, cur[1] + dc

                    if newR < 0 or newC < 0 or newR >= len(grid) or newC >= len(grid[0]) or grid[newR][newC] != (2**31 -1):
                        continue
                    else:
                        # we have a valid neighbor that is land, add it to queue to be processed
                        q.append((newR,newC))

                # add all the neighbors to the queue
            distance += 1


        

        