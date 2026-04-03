"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        endHeap = []
        heapq.heapify(endHeap)

        intervals = sorted(intervals, key = lambda x: x.start)

        count = 0
        maxCount = 0
        for i in intervals:
            while endHeap and endHeap[0] <= i.start:
                heapq.heappop(endHeap)
                count -= 1
            count += 1
            maxCount = max(maxCount,count)
            heapq.heappush(endHeap,i.end)
        return maxCount


        