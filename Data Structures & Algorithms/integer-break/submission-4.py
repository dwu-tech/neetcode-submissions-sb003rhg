class Solution:
    def integerBreak(self, num: int) -> int:
        # k positive, break it up by taking a portion off
        # 4 -> 3, 1, break it up into 2 and 2
        # 12 try 11 and 1, try 10 and 2, try 9 and 3 so on 
        # basically current num, go up to half way, cause
        # don't want to try 9 and 3 and 3 and 9, right 
        # dfs approach, sub problemis waht i mentioned above
        # base case, if our n is 1 we just return, 1
        # try 1 * 3, dfs2*2: 4
        # n, dfs(i -n), dfs(i)
        # dfs(i -1) * 
        # save the max val, then return the max at the end maxval = max(curmax, cur computation)

        
        # 4 
        # 2
        # for i in range(2)
        # cur max = dfs(0) + dfs(4), or dfs(1),3 or dfs(2), 2

        # dfs at a number should have 
        # dfs at 5 should have 1*4, 2*3 should have the max 
        
        cache = {}
        def dfs(n):
            
            if n in cache:
                return cache[n]
            else:
                # 11 11//2 = 5 we will try 5 and 6 so its fine, 
                # rightnow thinking about how to say we want to mult the cur value
                #

                # if it is the OG number, we have to force a break,
                # if not, we can just keep the number as is,like for 2
                # if thats our top level, we HAVE to split into 1 and 1, but
                # if we are at 4 -> 2 and 2, we can leaveit as is no need to split it again
                curMax = 0 if num == n else n
                for i in range(1,n):
                    curMax = max(curMax, dfs(i) * dfs(n-i))

                cache[n] = curMax
                return curMax
        return dfs(num)


        