class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        if desiredTotal == 0:
            return True
        max_score = sum(i + 1 for i in range(maxChoosableInteger))
        if max_score < desiredTotal:
            return False
        FULL = (1 << maxChoosableInteger) - 1
        status = {}

        def optimalForsee(state):
            if state in status:
                return status[state]
            mask, rem = state
            if rem <= 0:
                status[state] = False
                return status[state]
            for i in range(maxChoosableInteger):
                if mask & (1 << i) != 0:
                    continue
                new_mask = mask | (1 << i)
                new_rem = rem - (i + 1)
                if not optimalForsee((new_mask, new_rem)):
                    status[state] = True
                    return status[state]
            status[state] = False
            return status[state]

        return optimalForsee((0 & FULL, desiredTotal))
