class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parents = [i for i in range(len(edges)+1)]
        rank = [0 for i in range(len(edges)+1)]


        def find(node):
            while parents[node] != node:
                parents[node] = parents[parents[node]]
                node = parents[node]
            return node

            
            
                
        def union(v1, v2):
            parent1 = find(v1)
            parent2 = find(v2)

            rank1 = rank[parent1]
            rank2 = rank[parent2]

            if parent1 == parent2:
                return False
            else:
                if rank1>rank2:
                    parents[parent2] = parent1
                else:
                    parents[parent1] = parent2
                    if rank1 == rank2:
                        rank[parent2] += 1
            return True
        
        for v1,v2 in edges:
            if not union(v1,v2):
                return [v1,v2]


            


        #1
        # 2, 3, 4
        # 1,4 1,4

        

        