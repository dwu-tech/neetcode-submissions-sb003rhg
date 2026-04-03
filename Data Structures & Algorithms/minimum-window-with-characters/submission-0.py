class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tCount = collections.Counter(t)
        sCount = collections.defaultdict(int)


        want = len(tCount)
        have = 0

        r = 0
        l = 0
        windowSize = float("inf")
        window = (0,0)
        

        # X:1,Y:1,Z:1, tCount = 3
        #l = 0, r = 0
        # {O:1,U:0,Z:0,D:1,Y:1,X:1}
        #have = 1, 

        while r < len(s):
            sCount[s[r]] += 1

            if sCount[s[r]] == tCount[s[r]]:
                have += 1
            while have == want:
                if r-l+1 < windowSize:
                    windowSize = r-l+1
                    window = (l,r)
                sCount[s[l]] -= 1
                if s[l] in tCount and sCount[s[l]] < tCount[s[l]]:
                    have -= 1
                l+=1
            r+=1
        
        if windowSize == float("inf"):
            return ""
        
        return s[window[0]:window[1]+1]


        