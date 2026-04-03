class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # create an adj of guy is trusted by list of people
        # also need adj to check who a person trusts


        # key = person -> val = list of people they trust
        trusts = collections.defaultdict(list)

        # key = person -> val = the people who trust that person
        isTrusted = collections.defaultdict(list)


        for person1,person2 in trust:
            trusts[person1].append(person2)
            isTrusted[person2].append(person1)
        
        for i in range(1,n+1):
            if len(isTrusted[i]) == n - 1 and len(trusts[i]) == 0:
                return i
        return -1

        