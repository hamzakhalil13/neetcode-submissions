# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        s = set()
        while curr:
            if curr and curr.next == None:
                return False
            if curr.val in s:
                break
            
            s.add(curr.val)
            curr = curr.next
        
        return True
            
        