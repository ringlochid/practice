class Solution:
    def countAndSay(self, n: int) -> str:
        def helper(n):
            if n == 1:
                return "1"
            res = ""
            cnt = 0
            s = helper(n - 1)
            for i in range(len(s)):
                if i > 0 and s[i] != s[i - 1]:
                    res += str(cnt) + s[i - 1]
                    cnt = 0
                cnt += 1
            if cnt > 0:
                res += str(cnt) + s[-1]
            return res

        return helper(n)
