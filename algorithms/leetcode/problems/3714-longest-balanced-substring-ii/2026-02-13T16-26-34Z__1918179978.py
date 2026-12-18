class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        best = 0

        prefix_sum_1 = 0
        curr_c = ""

        for i in range(n):
            if s[i] != curr_c:
                curr_c = s[i]
                prefix_sum_1 = 1
            else:
                prefix_sum_1 += 1
            best = max(best, prefix_sum_1)

        def longestWithTwo(c1, c2):
            best = 0
            prefix = 0
            pref_to_idx = {0: 0}

            for i in range(n):
                if s[i] != c1 and s[i] != c2:
                    prefix = 0
                    pref_to_idx = {0: i + 1}
                    continue
                if s[i] == c1:
                    prefix += 1
                else:
                    prefix -= 1
                idx = pref_to_idx.get(prefix, -1)
                if idx == -1:
                    pref_to_idx[prefix] = i + 1
                else:
                    best = max(best, i - idx + 1)
            return best

        best = max(best, longestWithTwo("a", "b"))
        best = max(best, longestWithTwo("a", "c"))
        best = max(best, longestWithTwo("b", "c"))

        prefix_sum_3 = [0, 0]
        pref_to_idx = {(0, 0): 0}

        for i in range(n):
            if s[i] == "a":
                prefix_sum_3[0] += 1
                prefix_sum_3[1] += 1
            elif s[i] == "b":
                prefix_sum_3[0] -= 1
            else:
                prefix_sum_3[1] -= 1
            idx = pref_to_idx.get(tuple(prefix_sum_3), -1)
            if idx == -1:
                pref_to_idx[tuple(prefix_sum_3)] = i + 1
            else:
                best = max(best, i - idx + 1)

        return best
