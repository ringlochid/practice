class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        HOUR_BITS = 4
        MINUTE_BITS = 6

        def check(maxLimit, mask):
            return mask <= maxLimit

        def convertToString(hour, minute):
            mstr = str(minute) if len(str(minute)) == 2 else "0" + str(minute)
            return str(hour) + ":" + mstr

        @cache
        def dfs(hourMask, minuteMask, remOn):
            if remOn == 0:
                if not check(11, hourMask) or not check(59, minuteMask):
                    return []
                return [convertToString(hourMask, minuteMask)]
            res = []
            for i in range(HOUR_BITS):
                if (1 << i) & hourMask != 0:
                    continue
                nmask = (1 << i) | hourMask
                if not check(11, nmask):
                    continue
                res += dfs(nmask, minuteMask, remOn - 1)
            for i in range(MINUTE_BITS):
                if (1 << i) & minuteMask != 0:
                    continue
                nmask = (1 << i) | minuteMask
                if not check(59, nmask):
                    continue
                res += dfs(hourMask, nmask, remOn - 1)
            return res

        return list(set(dfs(0, 0, turnedOn)))
