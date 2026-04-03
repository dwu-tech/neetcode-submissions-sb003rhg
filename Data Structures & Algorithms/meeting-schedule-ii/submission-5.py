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
        assignment = 0
        availableRooms = []
        # 0,40, 55,60
        res = []
        heapq.heapify(heap) # store end times
        for i in range(len(intervals)):
            start = intervals[i].start
            end = intervals[i].end

            while heap and heap[0][0] <= start:
                endTime, recentlyVacated,index = heapq.heappop(heap)
                availableRooms.append(recentlyVacated)
                res.append((index,recentlyVacated))
                rooms -= 1
            rooms += 1
            if len(availableRooms) > 0:
                heapq.heappush(heap,(end,availableRooms.pop(),i))
            else:
                heapq.heappush(heap,(end,assignment,i))
                assignment += 1
        
        while heap:
            time,room,index = heapq.heappop(heap)
            res.append((index,room))
        mySet = set()
        for index,room in res:
            mySet.add(room)
        return len(mySet)
        
                


        