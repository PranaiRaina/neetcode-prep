# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        if not head or not head.next:
            return

        while fast and fast.next:
            before_middle = slow
            slow = slow.next
            fast = fast.next.next
            
        #slow is at middle
        prev = None
        while slow:
            nxt = slow.next #dont want to lose rest of list
            slow.next = prev
            prev = slow
            slow = nxt
        #reverse and now construct by interweaving

        first = head
        second = prev
        before_middle.next = None

        while first: 
            f_nxt = first.next
            s_next = second.next

            first.next = second
            if f_nxt:
                second.next = f_nxt

            first = f_nxt
            second = s_next







        