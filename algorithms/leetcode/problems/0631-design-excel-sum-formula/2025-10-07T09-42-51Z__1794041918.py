from typing import List, Iterable, Optional
import builtins


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        children: Optional[Iterable["TreeNode"]] = None,
        parents: Optional[Iterable["TreeNode"]] = None,
        ischanged: bool = False,
    ):
        self.val = val
        self.children = list(children) if children else []
        self.parents = set(parents) if parents else set()
        self.ischanged = ischanged


class Excel:
    def __init__(self, height: int, width: str):
        self.fomularsmat = [
            [TreeNode() for _ in range(ord(width) - 64)] for _ in range(height)
        ]

    def set(self, row: int, column: str, val: int) -> None:
        curr = self.fomularsmat[row - 1][ord(column) - 65]
        for ch in curr.children:
            ch.parents.discard(curr)
        curr.children.clear()
        curr.val = val
        curr.ischanged = True
        self.update(curr)

    def update(self, start):
        affected = set([start])
        q = deque([start])
        while q:
            u = q.popleft()
            for p in u.parents:
                if p not in affected:
                    affected.add(p)
                    q.append(p)

        indeg = {}
        for node in affected:
            if node is start:
                continue
            indeg[node] = 0
        for node in affected:
            for p in node.parents:
                if p in affected:
                    indeg[p] = indeg.get(p, 0) + 1

        q = deque([start])
        while q:
            u = q.popleft()
            for p in u.parents:
                if p in affected:
                    indeg[p] -= 1
                    if indeg[p] == 0:
                        s = 0
                        for ch in p.children:
                            s += ch.val
                        p.val = s
                        p.ischanged = False
                        q.append(p)
        start.ischanged = False

    def get(self, row: int, column: str) -> int:
        return self.fomularsmat[row - 1][ord(column) - 65].val

    def sum(self, row: int, column: str, numbers: List[str]) -> int:
        curr = self.fomularsmat[row - 1][ord(column) - 65]
        for ch in curr.children:
            ch.parents.discard(curr)
        curr.children.clear()

        def parse_cell(tok: str):
            c = tok[0]
            r = int(tok[1:])
            return r - 1, ord(c) - 65

        for pre in numbers:
            if ":" not in pre:
                r, c = parse_cell(pre)
                ch = self.fomularsmat[r][c]
                curr.children.append(ch)
                ch.parents.add(curr)
            else:
                left, right = pre.split(":")
                r1, c1 = parse_cell(left)
                r2, c2 = parse_cell(right)
                if r1 > r2:
                    r1, r2 = r2, r1
                if c1 > c2:
                    c1, c2 = c2, c1
                for rr in range(r1, r2 + 1):
                    for cc in range(c1, c2 + 1):
                        ch = self.fomularsmat[rr][cc]
                        curr.children.append(ch)
                        ch.parents.add(curr)

        s = 0
        for n in curr.children:
            s += n.val
        curr.val = s
        curr.ischanged = True
        self.update(curr)
        return curr.val
