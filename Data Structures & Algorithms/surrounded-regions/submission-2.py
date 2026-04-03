class Solution:
    def solve(self, board: List[List[str]]) -> None:

        edgeO = set()
        for i in range(len(board)):
            if board[i][0] == "O":
                edgeO.add((i,0))
            if board[i][len(board[0]) - 1] == "O":
                edgeO.add((i,len(board[0])-1))

        for j in range(len(board[0])):
            if board[0][j] == "O":
                edgeO.add((0,j))
            if board[len(board) - 1][j] == "O":
                edgeO.add((len(board) - 1,j))

        newEdgeO = set()
        def dfs(r,c):
            if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]) or board[r][c] == "X" or (r,c) in newEdgeO:
                return
            
            newEdgeO.add((r,c))
            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r-1,c)
            dfs(r,c-1)

        for edge in edgeO:
            dfs(edge[0],edge[1])
        for r in range(len(board)):
            for c in range(len(board[0])):
                if (r,c) not in newEdgeO:
                    board[r][c] = "X"
        print(newEdgeO)
            
            


        