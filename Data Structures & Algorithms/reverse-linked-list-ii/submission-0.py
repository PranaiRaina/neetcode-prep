# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        #from prob, we can see that left can equal right
        sentinel = dummy_pointer = ListNode(0, head)
        
        if left == right:
            return head

        curr = sentinel
        index = 0
        while curr:
            prev = curr
            curr = curr.next
            index+=1
            if index == left:
                left_node = left = curr
                before_l = prev
            if index == right:
                right_node = right = curr
                after_r = curr.next
        
        previous = None
        while left != after_r:
            nxt = left.next
            left.next = previous
            previous = left
            left = nxt
        
        before_l.next = right_node
        left_node.next = after_r

        return sentinel.next


        






