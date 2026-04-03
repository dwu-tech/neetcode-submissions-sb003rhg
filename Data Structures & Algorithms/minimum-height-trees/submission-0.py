class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        # tree, connecte4d graph, no cycle
        # given tree with n nodes, 0 to n-1
        # array of n-1 edges where edges[i] = a[i],b[i]= undirected edge
        # we need to get the minimum height after all edges, return a list of 
        # roots with that
        # sample: n = 5, edges = [[0,1],[3,1],[2,3],[4,1]]
        # 1 has height 3, 3 has height 2, 
        # 0 -> 1, im expecting this height to be 3,
        # for every given node, select it as the root, 
        # for each node 1->n, figure out the level of the lowest, once that is found
        # for each onewe want to return the lowest
        #  node by itsself, no node, no cycles, any other edge case? no

        # level order traversal, first thing to do is create adjacency list.
        #  v1,v2 in edges, create the v1 -> list of edges in v2, as v2-< list of edges in v1
        # for each node, we want to run a level order traversal fo rthe height,
        # each node returs the level, track smallest level we seen , and the resulting node

        import collections
        # Create adj list 
        adj = collections.defaultdict(list)
        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)


        # function to return the max depth of a tree
        def bfs(node):
            q = collections.deque()
            visited = set()
            q.append(node)
            level = 0
            while q:
                for i in range(len(q)):
                    cur = q.popleft()
                    visited.add(cur)
                    for nei in adj[cur]:
                        if nei not in visited:
                            q.append(nei)
                level += 1
            return level


        minHeight = float("inf")
        minHeightIndex = []
        for i in range(n):
            height = bfs(i)
            if height < minHeight:
                minHeight = height
                minHeightIndex = []
                minHeightIndex.append(i)
            elif height == minHeight:
                minHeightIndex.append(i)
        return minHeightIndex

        # for each value 0 to n -1, call that fucntion to return the max dept,
            # if that max depth is lower, we save it, if equal continue it
        
        # no edges, everything should be height 1, so we expect to see all the nodes
        

