# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.

        :type root: TreeNode
        :rtype: str
        """
        if not root:
            return ""
        ser = []
        q = deque([root])

        while q:
            width = len(q)
            for _ in range(width):
                node = q.popleft()
                if not node:
                    ser.append("N")
                    continue
                ser.append(str(node.val))
                q.append(node.left)
                q.append(node.right)
        while ser[-1] == "N":
            ser.pop()

        return ",".join(ser)

    def deserialize(self, data):
        """Decodes your encoded data to tree.

        :type data: str
        :rtype: TreeNode
        """
        if not data:
            return None

        values = data.split(",")
        root = TreeNode(int(values[0]))
        q = deque([root])
        nxt = 1

        while q and nxt < len(values):
            p = q.popleft()
            if nxt < len(values) and values[nxt] != "N":
                leftnode = TreeNode(int(values[nxt]))
                p.left = leftnode
                q.append(leftnode)
            nxt += 1
            if nxt < len(values) and values[nxt] != "N":
                rightnode = TreeNode(int(values[nxt]))
                p.right = rightnode
                q.append(rightnode)
            nxt += 1

        return root


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))
