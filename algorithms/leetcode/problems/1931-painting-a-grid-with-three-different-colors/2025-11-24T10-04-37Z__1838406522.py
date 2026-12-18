class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        MOD = 10**9 + 7
        MASK = (1 << 2) - 1

        def get_color(state, r):
            return (state >> (2 * r)) & MASK

        def _check_states(state):
            for r in range(1, m):
                if get_color(state, r) == get_color(state, r - 1):
                    return False
            for r in range(m):
                if get_color(state, r) >= 3:
                    return False
            return True

        def _valid_states(m):
            states = []
            for i in range(1 << (m * 2)):
                if _check_states(i):
                    states.append(i)
            return states

        def _check_adj_col(s1, s2):
            for r in range(m):
                if get_color(s1, r) == get_color(s2, r):
                    return False
            return True

        def _compute_compatible_col(valid_states):
            compatible = defaultdict(list)
            for state_prev in valid_states:
                for state_curr in valid_states:
                    if _check_adj_col(state_prev, state_curr):
                        compatible[state_prev].append(state_curr)
            return compatible

        valid_states = _valid_states(m)
        if n == 1:
            return len(valid_states)

        compatible = _compute_compatible_col(valid_states)
        state_to_idx = {s: i for i, s in enumerate(valid_states)}
        s = len(valid_states)

        DP = [1] * s

        for _ in range(n - 1):
            NEW = [0] * s
            for i in range(s):
                if DP[i] == 0:
                    continue
                for state in compatible[valid_states[i]]:
                    idx = state_to_idx[state]
                    NEW[idx] = (NEW[idx] + DP[i]) % MOD
            DP = NEW

        return sum(DP) % MOD
