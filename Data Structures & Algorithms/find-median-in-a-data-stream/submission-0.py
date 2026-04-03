class MedianFinder:

    def __init__(self):
        # hold the smaller values
        self.maxHeap = []

        # hold the larger values
        self.minHeap = []


    def addNum(self, num: int) -> None:
        if not self.maxHeap or num <= -self.maxHeap[0]:
            heapq.heappush(self.maxHeap, -num)
        else:
            heapq.heappush(self.minHeap, num)


        if len(self.minHeap) - len(self.maxHeap) > 0:
            cur = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, cur * -1)
        if len(self.maxHeap) - len(self.minHeap) > 1:
            cur = heapq.heappop(self.maxHeap) * -1
            heapq.heappush(self.minHeap, cur)
        

        

    def findMedian(self) -> float:
        if len(self.maxHeap) == len(self.minHeap) and len(self.maxHeap) > 0:
            return ((self.maxHeap[0]* -1) + self.minHeap[0])/2
        else:
            return (self.maxHeap[0] * -1)
        
        