from sortedcontainers import SortedDict


class Node:
    def __init__(self, val=0, prev=None, nxt=None, chi=None):
        self.val = val
        self.prev = prev
        self.next = nxt
        self.child = chi


class MaxStack:

    def __init__(self):
        self.S = SortedDict()
        self.id = 10**9 + 7
        self.head = Node(self.id)
        self.tail = Node(self.id)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _pop_node_from_dict(self, key):
        curr_tail = self.S[key]
        if not curr_tail.prev:
            del self.S[key]
            return
        curr_tail = curr_tail.prev
        self.S[key] = curr_tail
        return

    def _add_to_dict(self, key, n):
        pn = Node(chi=n)
        if key not in self.S:
            self.S[key] = pn
            return
        curr_tail = self.S[key]
        curr_tail.next = pn
        pn.prev = curr_tail
        self.S[key] = pn
        return

    def _add_node_to_list(self, n):
        prev = self.tail.prev
        prev.next = n
        n.prev = prev
        n.next = self.tail
        self.tail.prev = n
        return

    def _pop_node_from_list(self):
        curr_tail = self.tail.prev
        if curr_tail.val == self.id:
            raise Error("No node to pop")
        prev = curr_tail.prev
        prev.next = self.tail
        self.tail.prev = prev
        return

    def _remove_ndoe_from_list(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        return

    def push(self, x: int) -> None:
        node = Node(x)
        self._add_to_dict(x, node)
        self._add_node_to_list(node)
        return

    def pop(self) -> int:
        key = self.top()
        self._pop_node_from_dict(key)
        self._pop_node_from_list()
        return key

    def top(self) -> int:
        return self.tail.prev.val

    def peekMax(self) -> int:
        last_key, _ = self.S.peekitem(-1)
        return last_key

    def popMax(self) -> int:
        last_key, last_parent = self.S.peekitem(-1)
        node = last_parent.child
        self._remove_ndoe_from_list(node)
        self._pop_node_from_dict(last_key)
        return last_key


# Your MaxStack object will be instantiated and called as such:
# obj = MaxStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.peekMax()
# param_5 = obj.popMax()
