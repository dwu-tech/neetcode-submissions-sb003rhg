class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        tickets = sorted(tickets)

        adj = collections.defaultdict(list)

        for start,end in tickets:
            adj[start].append(end)


        res = ["JFK"]

        def dfs(city):
            if len(res) == len(tickets) + 1:
                #True means a valid dfs
                return True
            if len(adj[city]) == 0:
                return False
            tmp = adj[city]
            for i,nextCity in enumerate(tmp):
                adj[city].pop(i)
                res.append(nextCity)
                if dfs(nextCity):
                    return True
                res.pop()
                adj[city].insert(i, nextCity)
            return False
        dfs("JFK")
        return res
            