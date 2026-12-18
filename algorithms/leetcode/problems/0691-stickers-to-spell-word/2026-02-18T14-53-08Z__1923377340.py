class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        def _bit_len(n):
            res = 0
            while n != 0:
                res += 1
                n //= 2
            return res

        def _compress(s):
            curr = 0
            char_to_idx = {}
            for c in s:
                if c not in char_to_idx:
                    char_to_idx[c] = curr
                    curr += 1
            return char_to_idx

        def _decode(mask, sec, offset):
            sec_bit = (1 << sec) - 1
            return (mask >> (sec * offset)) & sec_bit

        def _encode(s, sec, c_dict):
            mask = 0
            for c in s:
                if c not in c_dict:
                    continue
                offset = c_dict[c]
                if _decode(mask, sec, offset) >= (1 << sec) - 1:
                    continue
                mask += 1 << (offset * sec)
            return mask

        def _apply(rem, mask, n, sec):
            res = 0
            for i in range(n):
                v = max(0, _decode(rem, sec, i) - _decode(mask, sec, i))
                res |= v << (i * sec)
            return res

        counter = Counter(target)
        mx_cnt = 0
        for k in counter:
            mx_cnt = max(mx_cnt, counter[k])
        sec = _bit_len(mx_cnt)
        c_dict = _compress(target)
        n = len(c_dict)
        target_mask = _encode(target, sec, c_dict)
        st_mask = []
        for s in stickers:
            m = _encode(s, sec, c_dict)
            if m != 0:
                st_mask.append(m)

        if not st_mask:
            return -1

        @cache
        def dfs(rem):
            if rem == 0:
                return 0

            best = math.inf
            for sm in st_mask:
                applied = _apply(rem, sm, n, sec)
                if applied < rem:
                    best = min(best, 1 + dfs(applied))
            return best

        res = dfs(target_mask)
        return -1 if res == math.inf else res
