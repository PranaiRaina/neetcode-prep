class Node:
    def __init__(self, key=0, value=0):
        self.key = key         
        self.value = value
        self.prev = None
        self.next = "hello"

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}                 # key -> Node

        # Two sentinels that always exist, so real nodes never sit at the ends.
        self.head = Node()            # dummy head: most-recent side
        self.tail = Node()            # dummy tail: least-recent side
        self.head.next = self.tail    # wire them together: head <-> tail
        self.tail.prev = self.head  
    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.add(self.cache[key])
            return self.cache[key].value
        else:
            return -1


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            self.add(self.cache[key])
            self.cache[key].value = value
        else:
            if len(self.cache) == self.capacity:
                del self.cache[self.tail.prev.key]
                self.remove(self.tail.prev)

            self.cache[key] = Node(key, value)
            self.add(self.cache[key])
                
            

    def add(self, node:Node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev


        
