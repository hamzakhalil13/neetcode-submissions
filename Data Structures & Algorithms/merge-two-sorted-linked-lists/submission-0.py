# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        newhead = res

        while list1 and list2:
            if list1.val > list2.val:
                newhead.next = list2
                list2= list2.next
            else:
                newhead.next = list1
                list1 = list1.next
            newhead = newhead.next
        
        if list1:
            newhead.next = list1
        if list2: 
            newhead.next = list2
        
        return res.next