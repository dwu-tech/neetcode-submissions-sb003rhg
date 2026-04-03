class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # 3 different scenarios
        # 2 1, , at 1,  previous height can no longer fully extend, pop and calc area
        # 1 2, extending on, monotinc increasing stack
        # if equal we can still extend on


        #each item, we add on to our stack
        # if the current is less, pop, and calc area, other wise extending
        #calcualte area by saving index
        
        #index, value
        stack = []
        maxArea = 0

        for i in range(len(heights)):
            cur = heights[i]
            if len(stack) == 0 or len(stack) and cur >= stack[-1][1]:
                stack.append((i,cur))
            else:
                addingIndex = i
                while len(stack) and stack[-1][1] > cur:
                    index, popped = stack.pop()
                    addingIndex = index
                    maxArea = max(maxArea,(i - index)*popped)
                stack.append((addingIndex,cur))

        while len(stack):
            index,popped = stack.pop()
            maxArea = max((len(heights) - index)*popped,maxArea)
        return maxArea