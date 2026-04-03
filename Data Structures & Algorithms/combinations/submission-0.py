class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        res = []
        mySet = set()
        for i in range(n):
            mySet.add(i+1)

    


        def dfs(curK, curRes,curIndex):
            if curK == 0:
                res.append(curRes.copy())
            else:
                for i in range(curIndex,n):
                    if i+1 in mySet:
                        mySet.remove(i+1)
                        curRes.append(i+1)
                        dfs(curK-1,curRes,i+1)
                        curRes.pop()
                        mySet.add(i+1)
        dfs(k,[],0)
        return res
            

        