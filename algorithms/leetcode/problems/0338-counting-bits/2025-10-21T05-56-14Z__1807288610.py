class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0]
        if n == 0:
            return res
        c = 0
        while n:
            k = len(res)
            curr = 2**c
            for i in range(min(n, curr)):
                res.append(res[i] + 1)
            if n > curr:
                n -= curr
                c += 1
            else:
                break
        
        return res
            