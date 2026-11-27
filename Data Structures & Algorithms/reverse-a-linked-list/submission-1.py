# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            nxt = curr.next # nxt 1, 2 3
            curr.next = prev # 0->None 1-> 0 2->1
            prev = curr #0 1 2
            curr = nxt #1 2
        return prev
       