# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0,head)
        lastNodeInPrev = dummy


        def getKth(cur,k):
            while cur != None and k > 0:
                cur = cur.next
                k -= 1
            return cur
        

        while True:
            kth = getKth(lastNodeInPrev,k)
            if not kth:
                break
            
            # 1 2 3 4 5 6
            # prev ->4
            # cur = 1
            # cur.next = 4
            # prev = 1 
            # cur = 2
            # prev = 3, cur = 4
            # 3 -> 2 -> 1 -> 4

            groupNext = kth.next
            prev = groupNext
            cur = lastNodeInPrev.next

            while cur != groupNext:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp

            ## 3 -> 2 -> 1 -> 4
            #last node in prev.next rn is 1, 
            #last node in prev.next = first node in next group


            tmp = lastNodeInPrev.next
            lastNodeInPrev.next = kth
            lastNodeInPrev = tmp
        return dummy.next




