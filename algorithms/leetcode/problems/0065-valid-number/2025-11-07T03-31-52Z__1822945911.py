class Solution:
    def isNumber(self, s: str) -> bool:
        digits = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}
        sign = {"+", "-"}
        exp = {"e", "E"}
        k = len(s)

        def plainnum(left):
            if left >= k:
                return 0
            if s[left] not in digits:
                return 0
            return 1 + plainnum(left + 1)

        def numnosignnoexp(left):
            point_offset = plainnum(left)
            if left + point_offset >= k:
                return point_offset
            if s[left + point_offset] == ".":
                nxt = plainnum(left + point_offset + 1)
                if nxt + point_offset == 0:
                    return 0
                return point_offset + nxt + 1
            return point_offset

        def check(left):
            if s[left] in sign:
                curr = 1
                nxt = numnosignnoexp(left + 1)
            else:
                curr = 0
                nxt = numnosignnoexp(left)
            if not nxt:
                return False
            curr += nxt
            if curr >= k:
                return True
            if s[curr] not in exp:
                return False
            curr += 1
            if curr >= k:
                return False
            if s[curr] in sign:
                curr += 1
            nxt = plainnum(curr)
            if not nxt or curr + nxt < k:
                return False
            return True

        return check(0)
