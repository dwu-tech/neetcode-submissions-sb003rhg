# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # remove nth node from end
        # 1 2 3 4, remove node 3 because 3, is the 2nd last one
        # How to remove a node? node before's next value
        # is gonna be equal to the node we want to remove's next val

        #Get to the node we want to remove
        #2nd part, actually removing it

        # prev pointer and current pointer for remove portion
        # Get the length of list, subtract n, then travel 
        # length - n where current is equal to that index
        # increment current pointer (starting at head) len - n times


        prev = None
        cur = head
        size = 0

        while cur:
            size += 1
            prev = cur
            cur = cur.next

        removalIndex = size - n + 1
        if removalIndex == 1:
            return head.next

        prev = None 
        cur = head
        while cur:
            removalIndex -= 1
            if removalIndex == 0:
                if prev:
                    prev.next = cur.next
                    break
            prev = cur
            cur = cur.next
        if prev:
            return head
        else:
            return None
        

