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

        # NEW: positions of each color
        pos = defaultdict(list)
        for i, c in enumerate(boxes):
            pos[c].append(i)

        mem = {}

        def exploitBoxes(state):
            if state in mem:
                return mem[state]

            l, r, k = decode(state)

            if l > r:
                mem[state] = 0
                return 0

            if l == r:
                mem[state] = (1 + k) ** 2
                return mem[state]

            best = (1 + k) ** 2 + exploitBoxes(encode(l + 1, r, 0))

            color = boxes[l]
            idxs = pos[color]
            # Only consider m in [l+1, r] where boxes[m] == boxes[l]
            lo = bisect_left(idxs, l + 1)
            hi = bisect_right(idxs, r)

            for m in idxs[lo:hi]:
                mid_score = 0 if (m - l <= 1) else exploitBoxes(encode(l + 1, m - 1, 0))
                best = max(best, mid_score + exploitBoxes(encode(m, r, k + 1)))

            mem[state] = best
            return best

        return exploitBoxes(encode(0, n - 1, 0))
