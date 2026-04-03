class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # we alwasy want to process the shortest task
        # we can use heap data structure to efficiently get the
        # shortest task
        # heap will also sort by the ID as well


        heap = []

        curTime = 0

        newTasks = []

        for i in range(len(tasks)):

            newTasks.append([tasks[i][0],tasks[i][1],i])

        newTask = collections.deque(sorted(newTasks))
        curTime = newTask[0][0]
        heap = []
        heapq.heappush(heap,(newTask[0][1],newTask[0][2]))
        newTask.popleft()
        res = []

        while len(newTask) > 0:
            #if nothing in heap add stuff to our queue
            
            
            while len(heap) > 0:
                curProcTime,curIndex = heapq.heappop(heap)
                curTime += curProcTime
                while len(newTask) > 0 and newTask[0][0] <= curTime:
                    qTime,procTime,index = newTask.popleft()
                    heapq.heappush(heap,(procTime, index))
                res.append(curIndex)
            if len(newTask) > 0:
                heapq.heappush(heap,(newTask[0][1],newTask[0][2]))
                newTask.popleft()
            
        return res






        #  Sort by the time and the index
        # process a task, while we have available tasks 
        # pop left from the sorted 

        