class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:

        sumMatchSticks = sum(matchsticks)
        if sumMatchSticks%4 != 0:
            return False
        target = sumMatchSticks // 4

        curCycle = set()
        def dfs(curSum, numSides, i):
            if numSides == 3:
                return True
                
            if i == len(matchsticks):
                return False
            
         
            res = False
            for index in range(i, len(matchsticks)):
                if index not in curCycle:
                    curCycle.add(index)
                    if curSum + matchsticks[index] == target:
                        res = res or dfs(0,numSides + 1, 0)
                        if res:
                            return True
                    else:
                        res = res or dfs(curSum + matchsticks[index],numSides,index+1)
                        if res:
                            return True
                    curCycle.remove(index)
            return res

        return dfs(0,0,0)
            
        