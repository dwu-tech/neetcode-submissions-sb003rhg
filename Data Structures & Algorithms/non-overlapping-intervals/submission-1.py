class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key = lambda x: x)

        # 1.   2
        # 1.       3
        #.       2     5


        #.  1.           5
                 # 2 3
          

        recentStart = float('-inf')
        recentFinish = float('-inf')
        removals = 0

        for start,end in intervals:
            if start >= recentFinish:
                recentStart = start
                recentFinish = end
            else:
                removals += 1
                recentStart = start
                recentFinish = min(recentFinish,end)
        return removals

                
