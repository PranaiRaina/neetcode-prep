class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:

    def __init__(self):
        self.container = [ListNode(0, 0) for i in range(10000)]

    def put(self, key: int, value: int) -> None:
        idx = self.hash(key)
        curr = self.container[idx]
        while curr.next:
            if curr.next.key == key:
                curr.next.val = value
                return
            curr = curr.next
        curr.next = ListNode(key, value)
    def get(self, key: int) -> int:
        idx = self.hash(key)
        curr = self.container[idx]
        while curr.next:
            if curr.next.key == key:
                return curr.next.val
            curr = curr.next
        return -1

    def remove(self, key: int) -> None:
        idx = self.hash(key)
        curr = self.container[idx]
        while curr.next: #node->node->node
            if curr.next.key == key:
                curr.next = curr.next.next
                return
            curr = curr.next

    def hash(self, key):
        idx = key % len(self.container)
        return idx
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)