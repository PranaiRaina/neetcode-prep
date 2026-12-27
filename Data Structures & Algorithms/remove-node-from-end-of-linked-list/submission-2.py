# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        temp = head
        while temp:
            count+=1
            temp = temp.next
        
        to_remove = count - n 
        if to_remove == 0:
            return head.next
        counter = 0
        temp2 = head
        while temp2:
            counter+=1
            prev = temp2
            temp2 = temp2.next
            if counter == to_remove:
                prev.next = temp2.next
                break
        return head
