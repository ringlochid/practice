class SegTree:
    def __init__(self, n: int):
        self.n = n
        self.minv = [0] * (4 * n)
        self.maxv = [0] * (4 * n)
        self.lazy = [0] * (4 * n)

    def _apply(self, idx: int, add: int) -> None:
        self.minv[idx] += add
        self.maxv[idx] += add
        self.lazy[idx] += add

    def _push(self, idx: int) -> None:
        add = self.lazy[idx]
        if add != 0:
            self._apply(idx * 2, add)
            self._apply(idx * 2 + 1, add)
            self.lazy[idx] = 0

    def add(self, ql: int, qr: int, add: int) -> None:
        if ql > qr:
            return
        self._add(1, 0, self.n - 1, ql, qr, add)

    def _add(self, idx: int, l: int, r: int, ql: int, qr: int, add: int) -> None:
        if qr < l or r < ql:
            return
        if ql <= l and r <= qr:
            self._apply(idx, add)
            return
        self._push(idx)
        m = (l + r) // 2
        self._add(idx * 2, l, m, ql, qr, add)
        self._add(idx * 2 + 1, m + 1, r, ql, qr, add)
        self.minv[idx] = min(self.minv[idx * 2], self.minv[idx * 2 + 1])
        self.maxv[idx] = max(self.maxv[idx * 2], self.maxv[idx * 2 + 1])

    def find_leftmost_zero(self, ql: int, qr: int) -> Optional[int]:
        if ql > qr:
            return None
        return self._find(1, 0, self.n - 1, ql, qr)

    def _find(self, idx: int, l: int, r: int, ql: int, qr: int) -> Optional[int]:
        if qr < l or r < ql:
            return None
        if self.minv[idx] > 0 or self.maxv[idx] < 0:
            return None
        if l == r:
            return l
        self._push(idx)
        m = (l + r) // 2
        left = self._find(idx * 2, l, m, ql, qr)
        if left is not None:
            return left
        return self._find(idx * 2 + 1, m + 1, r, ql, qr)


class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        n = len(nums)
        st = SegTree(n)
        last = {}
        ans = 0

        for r, x in enumerate(nums):
            p = last.get(x, -1)
            delta = 1 if (x % 2 == 0) else -1
            st.add(p + 1, r, delta)
            last[x] = r

            l = st.find_leftmost_zero(0, r)
            if l is not None:
                ans = max(ans, r - l + 1)

        return ans
