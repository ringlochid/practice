class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        res = 0
        if n == 1:
            return 1

        for le in range(n - 1):
            counter = defaultdict(int)
            pref_max_cnt = 0
            dis_cha_cnt = 0
            max_cha_cnt = 0
            for ri in range(le, n):
                if counter[s[ri]] == 0:
                    dis_cha_cnt += 1
                counter[s[ri]] += 1
                if counter[s[ri]] > pref_max_cnt:
                    pref_max_cnt = counter[s[ri]]
                    max_cha_cnt = 0
                if counter[s[ri]] == pref_max_cnt:
                    max_cha_cnt += 1
                if dis_cha_cnt == max_cha_cnt:
                    res = max(res, ri - le + 1)
            
        return res