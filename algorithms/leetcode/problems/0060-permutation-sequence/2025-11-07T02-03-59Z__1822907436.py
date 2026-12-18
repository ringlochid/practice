class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        perm = []
        seen = set()
        cnt = 0

        def backtrack():
            nonlocal cnt
            if len(perm) == n:
                cnt += 1
                if cnt == k:
                    return True
                else:
                    return False
            for i in range(1, n + 1):
                if i in seen:
                    continue
                seen.add(i)
                perm.append(i)
                if backtrack():
                    return True
                perm.pop()
                seen.remove(i)
            return False

        backtrack()
        return "".join([str(n) for n in perm])
