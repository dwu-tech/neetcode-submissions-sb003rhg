# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        def mergeTwoLists(l1,l2):
            head = ListNode()
            cur = head
            while l1 and l2:
                if l1.val < l2.val:
                    cur.next = l1
                    l1 = l1.next
                else:
                    cur.next = l2
                    l2 = l2.next
                cur = cur.next
            if l2:
                cur.next = l2
            elif l1:
                cur.next = l1
            
            return head.next
        

        currRound = lists
        tmpList = []

        while len(currRound) > 1:
            tmpList = []
            for i in range(0,len(currRound),2):
                tmp = mergeTwoLists(currRound[i],currRound[i+1] if (i+1) < len(currRound) else None)
                tmpList.append(tmp)
            currRound = tmpList
        return tmpList[0]
        
        

        
        
            
