class Solution:
    def shortestSuperstring(self, words: List[str]) -> str:
        # suffix + lps
        def _lps(word):
            lps = [0] * len(word)
            j = 0
            for i in range(1, len(word)):
                while j > 0 and word[i] != word[j]:
                    j = lps[j - 1]
                if word[i] == word[j]:
                    j += 1
                    lps[i] = j
            return lps

        def distance(s1, s2):
            sep = "#"
            s = s2 + sep + s1
            lps = _lps(s)
            return lps[-1]

        k = len(words)
        overlapping = [[0] * k for _ in range(k)]

        for s1_idx in range(k):
            for s2_idx in range(k):
                overlapping[s1_idx][s2_idx] = distance(words[s1_idx], words[s2_idx])

        # hamiltoninan path problem, bit masking + DP
        bit_mask = 1 << k
        dp = [[-1 for _ in range(k)] for _ in range(bit_mask)]
        parent = [[-1 for _ in range(k)] for _ in range(bit_mask)]

        for i in range(k):
            dp[1 << i][i] = len(words[i])

        for mask in range(1, bit_mask):
            for w in range(k):
                if not (1 << w) & mask:
                    continue
                pmask = (1 << w) ^ mask
                best = math.inf
                curr_len = len(words[w])
                for cnt in range(k):
                    if (1 << cnt) & pmask == (1 << cnt):
                        trying = dp[pmask][cnt] + curr_len - overlapping[cnt][w]
                        if trying < best:
                            dp[mask][w] = trying
                            parent[mask][w] = cnt
                            best = trying

        # reconstruct shotest superstring
        order = []
        start_idx = -1
        best_curr = math.inf

        for i in range(k):
            if dp[bit_mask - 1][i] < best_curr:
                start_idx = i
                best_curr = dp[bit_mask - 1][i]

        curr_mask = bit_mask - 1
        nxt = start_idx

        for i in range(k - 1, -1, -1):
            order.append(nxt)
            tmp = nxt
            nxt = parent[curr_mask][nxt]
            curr_mask ^= 1 << tmp

        order.reverse()

        res = words[order[0]]
        for a, b in zip(order, order[1:]):
            res += words[b][overlapping[a][b] :]

        return res
