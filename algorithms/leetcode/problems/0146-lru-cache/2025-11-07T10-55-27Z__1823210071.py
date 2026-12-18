class Node:
    def __init__(self, val=0, nxt=None, prev=None):
        self.val = val
        self.next = nxt
        self.prev = prev


class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Input should be positive")
        self.capacity = capacity
        self.cache = {}
        self.nodes = {}
        self.id = 10 ** 9
        self.head = Node(self.id)
        self.tail = Node(self.id)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.inuse = 0

    def order(self, key):
        curr = self.nodes[key]
        if curr.next.val == self.id:
            return
        if self.inuse <= 1:
            return
        curr = self.nodes[key]
        par = curr.prev
        chi = curr.next
        par.next = chi
        chi.prev = par
        curr.prev = self.tail.prev
        self.tail.prev.next = curr
        curr.next = self.tail
        self.tail.prev = curr
        return

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.order(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = value
            self.order(key)
            return
        self.cache[key] = value
        self.nodes[key] = Node(key, None, self.tail)
        last = self.tail.prev 
        last.next = self.nodes[key]
        self.nodes[key].prev = last
        self.nodes[key].next = self.tail
        self.tail.prev = self.nodes[key]
        self.inuse += 1
        if self.inuse > self.capacity:
            dk = self.head.next.val
            lru = self.head.next.next
            lru.prev = self.head
            self.head.next = lru
            del self.cache[dk]
            del self.nodes[dk]
            self.inuse -= 1


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
