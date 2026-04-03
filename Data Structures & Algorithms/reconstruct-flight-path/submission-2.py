class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        #JFK is the start,
        # MAybe adj list? jfk Directed adj,
        # for each ticket, 
        # some sort of dfs, instead of visisted, we have 
        #hashmap of city, and counts we can visit
        # each time we visit, we decrement it


        # sort the adj list to get it in order?

        #jfk ->sea houston
        # sea -> jfk
        # houston jfk   
        import collections

        adj = collections.defaultdict(list)
        for start,end in tickets:
            adj[start].append(end)
        for key in adj:
            adj[key] = sorted(adj[key])

        res = ["JFK"]

        
        def dfs(city):
            if len(res) == len(tickets) + 1:
                return True
            if len(adj[city]) == 0:
                return False
            temp = adj[city]
            for i,dest in enumerate(temp):
                adj[city].pop(i)
                res.append(dest)
                if dfs(dest):
                    return True
                adj[city].insert(i,dest)
                res.pop()
            return False
        dfs("JFK")
        return res

