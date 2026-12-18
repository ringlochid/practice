class Solution:
    def canWin(self, currentState: str) -> bool:
        n = len(currentState)
        MASK = (1 << n) - 1
        def parser(state):
            res = 0
            for i in range(n):
                if state[n - 1 - i] == '+':
                    res += 1 << i
            return res & MASK
        def dfs(mask):
            if not mask:
                return False
            for i in range(n - 1):
                curr_m = 0b11 << i
                if not curr_m & mask == curr_m:
                    continue
                if not dfs(mask ^ curr_m):
                    return True
            return False

        return dfs(parser(currentState))