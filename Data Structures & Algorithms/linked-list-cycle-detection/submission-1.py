# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        res = True
        s = set()
        while curr:
            if curr.next == None:
                res= False
            if curr.val in s:
                break
            
            s.add(curr.val)
            curr = curr.next
        
        return res
            
        