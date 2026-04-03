class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        #valid tree, no cycles, every node connected
        # save the previous node also so we don't go back
        adj = collections.defaultdict(list)

        for edge1,edge2 in edges:
            adj[edge1].append(edge2)
            adj[edge2].append(edge1)

        cycle = set()
        def dfs(cur,prev):
            if cur in cycle:
                return False
            cycle.add(cur)
            for i in range(len(adj[cur])):
                if adj[cur][i] == prev:
                    continue
                if not dfs(adj[cur][i], cur):
                    return False
            return True
        return dfs(0,-1) and len(cycle) == n
        