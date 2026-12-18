class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        def valide(le, ri):
            curr = s[le : ri + 1]
            if len(curr) == 1:
                return True
            if curr[0] == "0":
                return False
            if int(curr) > 255:
                return False
            return True

        res = []
        curr = []
        n = len(s)

        def backtracking(curr_le):
            curr_len = len(curr)
            if curr_len == 4 and curr_le == n:
                res.append(".".join(curr))
            for ri in range(curr_le, n):
                if not valide(curr_le, ri):
                    continue
                curr.append(s[curr_le : ri + 1])
                backtracking(ri + 1)
                curr.pop()
            return False

        backtracking(0)
        return res
