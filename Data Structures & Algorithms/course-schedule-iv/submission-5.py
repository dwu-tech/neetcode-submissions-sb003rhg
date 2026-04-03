class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        adj = collections.defaultdict(list)
        for crs,pre in prerequisites:
            adj[crs].append(pre)
        

        cache = {}

        def dfs(crs,targetPre):

            if crs == targetPre:
                return True

            if (crs,targetPre) in cache:
                return cache[(crs,targetPre)]

            for pre in adj[crs]:
                if dfs(pre,targetPre):
                    cache[(crs,targetPre)] = True
                    return True
       
            cache[(crs,targetPre)] = False
            return False

        res = []

        for crs,pre in queries:
            res.append(dfs(crs,pre))
        return res

                
        
            