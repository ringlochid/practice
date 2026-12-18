class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        res = 0
        prev_cnt, curr_cnt = 0, 0
        curr_c = s[0]

        for i in range(len(s)):
            if s[i] == curr_c:
                curr_cnt += 1
                if prev_cnt > 0:
                    prev_cnt -= 1
                    res += 1
            else:
                curr_c = s[i]
                if curr_cnt > 0:
                    prev_cnt = curr_cnt - 1
                    res += 1
                else:
                    prev_cnt = 0
                curr_cnt = 1
        return res
                