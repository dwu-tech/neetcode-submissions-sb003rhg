class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastSeen = collections.defaultdict(int)

        for i in range(len(s)):
            lastSeen[s[i]] = i
        print(lastSeen)

        size = 0
        end = 0
        partitions = []

        for i in range(len(s)):
            size += 1

            end = max(end,lastSeen[s[i]])
            if i == end:
                partitions.append(size)
                size = 0
                continue
            
        return partitions
        