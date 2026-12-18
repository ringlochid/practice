class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        if all(n == 0 for n in nums):
            return '0'
            
        s_nums = [str(n) for n in nums]

        def compare(a, b):
            return int(a + b) > int(b + a)

        def merge(a1, a2):
            res = []
            n, m = len(a1), len(a2)
            p1, p2 = 0, 0
            while p1 < n and p2 < m:
                is_greater = compare(a1[p1], a2[p2])
                if is_greater:
                    res.append(a1[p1])
                    p1 += 1
                else:
                    res.append(a2[p2])
                    p2 += 1
            while p1 < n:
                res.append(a1[p1])
                p1 += 1
            while p2 < m:
                res.append(a2[p2])
                p2 += 1
            return res

        def sort(arr):
            n = len(arr)
            if n == 1:
                return arr
            mid = (n - 1) // 2
            left = sort(arr[0 : mid + 1])
            right = sort(arr[mid + 1 : n])
            return merge(left, right)

        sorted = sort(s_nums)
        return "".join(sorted)
            
