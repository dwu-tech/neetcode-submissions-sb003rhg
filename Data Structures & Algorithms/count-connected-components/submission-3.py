class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        parent = [i for i in range(n)]
        rank = [1 for i in range(n)]


        # parent = [0 0 1 1]
        # 1 != 0
        # parent[cur] = 0

        def find(cur):
            res = cur

            while res != parent[res]:
                # cur's parent is equal to cur's parent's parent
                parent[res] = parent[parent[res]]
                res = parent[res]
            return res

        def union(n1,n2):
            p1 = find(n1)
            p2 = find(n2)

            if p1 == p2:
                # did not performa. union
                return 0
            
            if rank[p2] > rank[p1]:
                parent[p1] = p2
                rank[p2] += 1
            else:
                parent[p2] = p1
                rank[p1] += 1
            return 1

        res = n
        for v1,v2 in edges:
            res -= union(v1,v2)
        return res

        