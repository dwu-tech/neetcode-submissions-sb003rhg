"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        s = []
        for interval in intervals:
            s.append([interval.start,interval.end])
        s = sorted(s)
    

        # 0 30, 5 10
        for i in range(1,len(s)):
            curStart,curEnd = s[i]
            prevStart,prevEnd = s[i-1]
            if prevEnd > curStart:
                return False
        return True
        
