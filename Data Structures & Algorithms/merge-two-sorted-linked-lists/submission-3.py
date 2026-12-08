# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        first, second = list1, list2
        head = ListNode()
        curr = head

        while first and second:
            if first.val < second.val:
                new = ListNode(first.val)
                first = first.next
            else:
                new = ListNode(second.val)
                second = second.next

            curr.next = new
            curr = new
        
        while first:
            new = ListNode(first.val)
            first = first.next
            curr.next = new
            curr = new

        while second:
            new = ListNode(second.val)
            second = second.next
            curr.next = new
            curr = new
        
        return head.next