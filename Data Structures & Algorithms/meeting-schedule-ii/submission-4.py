"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        intervals = sorted(intervals, key = lambda x: x.start)


        heap = []
        rooms = 0
        maxRooms = 0
        # 0,40, 55,60
        heapq.heapify(heap) # store end times
        for i in range(len(intervals)):
            start = intervals[i].start
            end = intervals[i].end

            while heap and heap[0] <= start:
                heapq.heappop(heap)
                rooms -= 1
            rooms += 1
            heapq.heappush(heap,end)
            maxRooms = max(rooms,maxRooms)
        return maxRooms
                


        