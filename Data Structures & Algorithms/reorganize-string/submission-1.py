class Solution:
    def reorganizeString(self, s: str) -> str:

        # heap, (freq, recently added counter, char)

        # need the recently added, for this example
        # a-> 2, b, c
        # pop a, add back to heap, they are all equal right, 
        # a might be chosen first again,
        # need a way to say we just added it,don't add again 
        recentAdded = 0
        sCount = collections.Counter(s)
        heap = []

        for key in sCount:
            freq = sCount[key]
            heap.append((freq * -1,0,key))
        heapq.heapify(heap)
        res = ""
        recentlyUsed = ""

        while heap:
            cur = heapq.heappop(heap)
            freq = (cur[0] * -1)
            counter = cur[1]
            key = cur[2]

            if key == recentlyUsed:
                if len(heap) > 0:
                    cur2 = cur
                    cur = heapq.heappop(heap)
                    heapq.heappush(heap,cur2)
                    freq = (cur[0] * -1)
                    counter = cur[1]
                    key = cur[2]
                else:
                    return ""
            

            if len(res) > 0 and key == res[-1]:
                return ""

            res += key
            recentlyUsed = res
            freq -= 1
            counter += 1
            if freq > 0:
                heapq.heappush(heap,(freq * -1, counter, key))
        return res

        