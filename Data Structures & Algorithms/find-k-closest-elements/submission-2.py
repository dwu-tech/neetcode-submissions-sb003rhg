class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        copy = arr.copy()
        for i in range(len(arr)):
            arr[i] = abs(x-arr[i])
        
        print(arr)
        minSum = float("inf")
        runningSum = 0
        l = 0
        res = [-1,-1]


        for r in range(len(arr)):
            runningSum += arr[r]
            if r-l+1 == k:
                if runningSum < minSum:
                    res = [l,r]
                    minSum = runningSum
                runningSum -= arr[l]
                l += 1

        # 15, 5 5 15 25
        # running = 15 continue
        #running = 20 
        #running < float("inf")
        #res = 0,1
        #minSum = 20
        #running -=10, running = 5 l+= 1
        #running is 10, 
            
        return copy[res[0]:res[1]+1]
        