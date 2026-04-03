class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        adj = {}
        for w in words:
            for c in w:
                adj[c] = set()
        
        for i in range(len(words) - 1):
            w1,w2 = words[i], words[i+1]
            minlen = min(len(w1),len(w2))
            if len(w1) > len(w2) and w1[:minlen] == w2[:minlen]:
                return ""
            for i in range(len(w1)):
                if w1[i] != w2[i]:
                    adj[w1[i]].add(w2[i])
                    break
        
        cycle = set()
        visited = set()
        res = []
        def dfs(node):
            if node in cycle:
                return True  # cycle detected
            if node in visited:
                return False  # already processed

            cycle.add(node)

            for child in adj[node]:
                if dfs(child):
                    return True

            cycle.remove(node)
            visited.add(node)
            res.append(node)
            return False
        
        for char in adj:
            if dfs(char):
                return ""
        res.reverse()
        return "".join(res)
            
        

        