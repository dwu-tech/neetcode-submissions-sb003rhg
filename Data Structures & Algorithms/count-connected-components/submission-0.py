class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = collections.defaultdict(list)
        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        
        #the idea is every dfs call, that will check all connected component
        # they will already be in the visited.


        # each time we start a dfs call that means its a fresh component
        # also need to track cycles
        visited = set()
        cycle = set()

        def dfs(node):
            if node in cycle or node in visited:
                return 
            cycle.add(node)
            for i in range(len(adj[node])):
                dfs(adj[node][i])
            cycle.remove(node)
            visited.add(node)
        
        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                res += 1
            else:
                continue
        return res


        