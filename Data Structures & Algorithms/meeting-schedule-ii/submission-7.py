"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        # first sort  by the starting time,
        # for a curretn room, 
        # we reserve a room by adding it on to a heap,
        # adding the end time, once we are past that end time
        # we know that a room si freed up


        newIntervals = sorted(intervals, key = lambda x:x.start)

        heap = []
        heapq.heapify(heap)
        curRooms = 0
        maxRooms = 0

        for i in range(len(newIntervals)):
            start = newIntervals[i].start
            end = newIntervals[i].end
            while len(heap) > 0 and heap[0] <= start:
                heapq.heappop(heap)
                curRooms -= 1
            heapq.heappush(heap, end)
            curRooms += 1
            maxRooms = max(maxRooms,curRooms)
        return maxRooms




                


        