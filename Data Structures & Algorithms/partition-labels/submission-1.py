class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        # grab the last occurence of char in s
        # start looking throuhg s
        # for a current char, set the end of str to the 
        # latest occurence of that char
        # if we happen to be at the latest occurence, we 
        # can call it a partition and append, then reset
        # else we continue expansion
        lastSeen = collections.defaultdict(int)

        for i in range(len(s)):
            lastSeen[s[i]] = i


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
        