class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        #For each cell, decision tree, up down left right, 
        # only increase, call recursively if the neighbor is greater
        #repeated work, can cache and then early return if we already visited

        ROWS = len(matrix)
        COLS = len(matrix[0])
        dirs = [[0,1],[0,-1],[1,0],[-1,0]]
        cache = {}
        

        def dfs(r,c):
            if((r,c)) in cache:
                return cache[(r,c)]
            else:
                cur = matrix[r][c]
                maxRes = 0
                for dr,dc in dirs:
                    newR,newC  = r+dr, c+dc
                    # this blocks us from going out of bounds
                    if newR >= ROWS or newC >= COLS or newR < 0 or newC < 0 or cur >= matrix[newR][newC]:
                        continue
                    else:
                        maxRes = max(maxRes, dfs(newR,newC))
                cache[(r,c)] = 1+maxRes
                return 1 + maxRes
        finalRes = 0
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in cache:
                    finalRes = max(dfs(r,c),finalRes)
                else:
                    finalRes = max(finalRes, cache[(r,c)])
        return finalRes