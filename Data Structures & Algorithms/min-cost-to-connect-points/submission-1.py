class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        adj = collections.defaultdict(list)

        for i in range(len(points)):
            for j in range(i+1,len(points)):
                val = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                adj[i].append((val,j))
                adj[j].append((val,i))
        
        cost = 0
        #point 0 has a cost 0 to get to itsself
        heap = [(0,0)]
        heapq.heapify(heap)
        visited = set()

        while heap and len(visited) < len(points):
            curCost,curNode = heapq.heappop(heap)
            if curNode in visited:
                continue
            visited.add(curNode)
            cost += curCost
            for distance,endNode in adj[curNode]:
                heapq.heappush(heap,(distance,endNode))


        return cost
        