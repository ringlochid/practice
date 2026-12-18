class Solution:
    def maxNumber(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        def pick(arr: List[int], t: int) -> List[int]:
            drop = len(arr) - t
            st = []
            for x in arr:
                while drop and st and st[-1] < x:
                    st.pop()
                    drop -= 1
                st.append(x)
            return st[:t]

        def greater(a: List[int], i: int, b: List[int], j: int) -> bool:
            while i < len(a) and j < len(b) and a[i] == b[j]:
                i += 1
                j += 1
            if j == len(b):
                return True
            if i == len(a):
                return False
            return a[i] > b[j]

        def merge(a: List[int], b: List[int], k: int) -> List[int]:
            i = j = 0
            out = []
            while len(out) < k:
                if greater(a, i, b, j):
                    out.append(a[i])
                    i += 1
                else:
                    out.append(b[j])
                    j += 1
            return out

        m, n = len(nums1), len(nums2)
        best = [0] * k
        start = max(0, k - n)
        end = min(k, m)
        for i in range(start, end + 1):
            a = pick(nums1, i)
            b = pick(nums2, k - i)
            cand = merge(a, b, k)
            if cand > best:
                best = cand
        return best
