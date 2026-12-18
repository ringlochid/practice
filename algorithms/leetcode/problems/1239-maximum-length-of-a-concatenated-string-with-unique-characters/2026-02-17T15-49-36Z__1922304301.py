class Solution:
    def maxLength(self, arr: List[str]) -> int:
        masks = []
        lens = []
        for s in arr:
            m = 0
            ok = True
            for ch in s:
                bit = 1 << (ord(ch) - ord('a'))
                if m & bit:
                    ok = False
                    break
                m |= bit
            if ok:
                masks.append(m)
                lens.append(len(s))

        best = 0
        n = len(masks)

        def dfs(i: int, used: int, curr_len: int) -> None:
            nonlocal best
            best = max(best, curr_len)
            for j in range(i, n):
                if used & masks[j]:
                    continue
                dfs(j + 1, used | masks[j], curr_len + lens[j])

        dfs(0, 0, 0)
        return best