class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:

        intervals = sorted(intervals, key = lambda x:x[0])

        # sort the intervals and queries
        # then for each query, continuously add on intervals
        # to our heap that fit within the query, 
        # for a heap, add on size of the interval, and endpoint
        # also need to peak at top, if cur query is after top, pop, keep popping


        heap = []
        res = {}
        heapq.heapify(heap)
        r = 0

        for q in sorted(queries):
            while r < len(intervals):
                start,end = intervals[r]
                if start <= q:
                    heapq.heappush(heap,(end-start+1, end))
                else:
                    break
                r+=1
                
            while len(heap) > 0:
                if heap[0][1] < q:
                    heapq.heappop(heap)
                else:
                    break

            
            if heap:
                res[q] = heap[0][0]
            else:
                res[q] = -1
        finalRes = []

        for q in queries:
            finalRes.append(res[q])
        return finalRes
            

            
            

        