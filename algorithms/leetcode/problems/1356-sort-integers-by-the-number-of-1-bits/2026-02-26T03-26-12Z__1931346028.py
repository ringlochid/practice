class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
        arr.sort()
        buckets = [[] for _ in range(32)]

        for n in arr:
            idx = n.bit_count()
            buckets[idx].append(n)

        res = []

        for i in range(32):
            for n in buckets[i]:
                res.append(n)

        return res
