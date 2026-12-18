class Node:
    def __init__(self, val=0, freq=1, next=None, prev=None):
        self.val = val
        self.freq = freq
        self.next = next
        self.prev = prev
        return


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodes_cnt = 0
        self.ID = 10**9 + 7
        self.head = Node(self.ID)
        self.tail = Node(self.ID)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = {}
        self.nodes = {}
        self.freq_heads = {}
        self.freq_tails = {}
        return

    def _insert_node(self, curr, tar_prev, tar_next):
        tar_prev.next = curr
        curr.prev = tar_prev
        curr.next = tar_next
        tar_next.prev = curr
        return

    def _order_node(self, curr, prev, next, tar_prev, tar_next):
        prev.next = next
        next.prev = prev
        tar_prev.next = curr
        curr.prev = tar_prev
        curr.next = tar_next
        tar_next.prev = curr
        return

    def _destory_node(self, curr):
        prev, next = curr.prev, curr.next
        prev.next = next
        next.prev = prev
        return

    def _init_freq_list(self, freq, prev, next):
        h = Node(self.ID)
        t = Node(self.ID)
        h.next = t
        t.prev = h
        self._insert_node(h, prev, next)
        self._insert_node(t, h, next)
        self.freq_heads[freq] = h
        self.freq_tails[freq] = t
        return

    def _check_freq_list(self, freq):
        return self.freq_heads[freq].next == self.freq_tails[freq]

    def _destory_freq_list(self, freq):
        prev = self.freq_heads[freq].prev
        next = self.freq_tails[freq].next
        prev.next = next
        next.prev = prev
        del self.freq_heads[freq]
        del self.freq_tails[freq]
        return

    def _handle_create(self, key):
        if 1 not in self.freq_heads or 1 not in self.freq_tails:
            self._init_freq_list(1, self.head, self.head.next)
        tar_next = self.freq_tails[1]
        tar_prev = tar_next.prev
        curr = Node(val=key, freq=1)
        self._insert_node(curr, tar_prev, tar_next)
        self.nodes[key] = curr
        self.nodes_cnt += 1
        return

    def _handle_increase(self, key):
        if key not in self.nodes:
            self._handle_create(key)
            return
        curr_node = self.nodes[key]
        curr_node.freq += 1
        curr_cnt = curr_node.freq
        curr_prev = curr_node.prev
        curr_next = curr_node.next
        if curr_cnt not in self.freq_heads or curr_cnt not in self.freq_tails:
            prev_freq = self.freq_tails[curr_cnt - 1]
            next_freq = prev_freq.next
            self._init_freq_list(curr_cnt, prev_freq, next_freq)
        tar_next = self.freq_tails[curr_cnt]
        tar_prev = tar_next.prev
        self._order_node(curr_node, curr_prev, curr_next, tar_prev, tar_next)
        if self._check_freq_list(curr_cnt - 1):
            self._destory_freq_list(curr_cnt - 1)
        return

    def _handle_delete(self):
        if self.head.next == self.tail:
            raise Exception("delete on empty list")
        curr = self.head
        while curr and curr.val == self.ID:
            curr = curr.next
        if not curr or curr.val == self.ID:
            raise Exception("error occured when delete")
        freq = curr.freq
        key = curr.val
        del self.cache[key]
        del self.nodes[key]
        self._destory_node(curr)
        if self._check_freq_list(freq):
            self._destory_freq_list(freq)
        self.nodes_cnt -= 1
        return

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self._handle_increase(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return
        if self.nodes_cnt >= self.cap and key not in self.cache:
            self._handle_delete()
        self.cache[key] = value
        self._handle_increase(key)
        return


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
