class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        leds = [
            (0, 1), (0, 2), (0, 4), (0, 8),
            (1, 1), (1, 2), (1, 4), (1, 8), (1, 16), (1, 32)
        ]

        res: List[str] = []

        def dfs(pos: int, h: int, m: int, left: int) -> None:
            if h > 11 or m > 59:
                return
            if left == 0:
                res.append(f"{h}:{m:02d}")
                return
            if pos == len(leds):
                return
            dfs(pos + 1, h, m, left)
            is_minute, val = leds[pos]
            if is_minute:
                dfs(pos + 1, h, m + val, left - 1)
            else:
                dfs(pos + 1, h + val, m, left - 1)

        dfs(0, 0, 0, turnedOn)
        return res
