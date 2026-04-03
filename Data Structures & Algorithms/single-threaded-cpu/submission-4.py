class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:

        heap = []
        newTasks = []
        res = []

        # Create a sorted deque with enqueueTime, procTime, index
        for i in range(len(tasks)):
            newTasks.append([tasks[i][0],tasks[i][1],i])
        newTask = collections.deque(sorted(newTasks))

        # Start processing the first task at its time
        # curTime keeps track of the time after proccessing a task
        curTime = newTask[0][0]

        # As long as we can process more tasks
        while len(newTask) > 0:

            # No tasks in our heap, push on the next available task
            heapq.heappush(heap,(newTask[0][1],newTask[0][2]))
            newTask.popleft()
            
            # When we have tasks in our heap, process the shortest length task and update the time
            while len(heap) > 0:
                curProcTime,curIndex = heapq.heappop(heap)
                curTime += curProcTime

                # While we have tasks in our queue and its past the enqueueTime,
                while len(newTask) > 0 and newTask[0][0] <= curTime:
                    qTime,procTime,index = newTask.popleft()
                    heapq.heappush(heap,(procTime, index))
                res.append(curIndex)
        return res


        