class Solution:
    def removeBoxes(self, boxes: List[int]) -> int:
        n = len(boxes)

        BIT_LEN = (n).bit_length()
        STATE_MASK = (1 << BIT_LEN) - 1

        def encode(l, r, k):
            return (
                ((l & STATE_MASK) << (2 * BIT_LEN))
                | ((r & STATE_MASK) << BIT_LEN)
                | (k & STATE_MASK)
            )

        def decode(key):
            l = (key >> (2 * BIT_LEN)) & STATE_MASK
            r = (key >> BIT_LEN) & STATE_MASK
            k = key & STATE_MASK
            return l, r, k

        mem = {}

        def exploitBoxes(state):
            # optimization 1
            l, r, k = decode(state)
            while l < r and boxes[l] == boxes[l + 1]:
                l += 1
                k += 1
            state = encode(l, r, k)
            if state in mem:
                return mem[state]
            if l > r:
                return 0
            if l == r:
                mem[state] = (1 + k) ** 2
                return mem[state]
            best = 0
            best = max(best, (1 + k) ** 2 + exploitBoxes(encode(l + 1, r, 0)))
            for m in range(l + 1, r + 1):
                if boxes[m] != boxes[l]:
                    continue
                mid_score = 0 if (m - l <= 1) else exploitBoxes(encode(l + 1, m - 1, 0))
                best = max(best, mid_score + exploitBoxes(encode(m, r, k + 1)))
            mem[state] = best
            return mem[state]

        return exploitBoxes(encode(0, n - 1, 0))
