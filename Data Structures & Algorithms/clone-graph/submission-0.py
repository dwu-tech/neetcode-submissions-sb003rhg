"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        
        visited = set()
        oldToNew = {}
        def dfs(cur):
            if cur in visited:
                return oldToNew[cur]
            visited.add(cur)
            oldToNew[cur] = Node(cur.val)
             
            for i in range(len(cur.neighbors)):
                oldToNew[cur].neighbors.append(dfs(cur.neighbors[i]))
            return oldToNew[cur]
        if not node:
            return
        dfs(node)
        return oldToNew[node]
        