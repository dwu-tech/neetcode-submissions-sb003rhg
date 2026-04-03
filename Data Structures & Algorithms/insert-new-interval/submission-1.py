class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        newStart, newEnd = newInterval
        index = len(intervals)  # default: end of list
        for i in range(len(intervals)):
            if newStart <= intervals[i][0]:
                index = i
                break
        intervals.insert(index, newInterval)

        print(intervals)
        newIntervals = []

        newIntervals.append(intervals[0])
        for i in range(1,len(intervals)):
            start,end = intervals[i]
            prevStart,prevEnd = newIntervals[-1]

            if start > prevEnd:
                newIntervals.append(intervals[i])

            if start <= prevEnd:
                newIntervals[-1] = [min(prevStart,start),max(prevEnd,end)]
        return newIntervals



                

            
        