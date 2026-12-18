class Solution:
    def toHex(self, num: int) -> str:
        if num < 0:
            num &= 0xFFFFFFFF
        if num == 0:
            return "0"
        digits = "0123456789abcdef"
        s = []
        while num:
            s.append(digits[num & 0xF]) # take low nibble
            num >>= 4
        return "".join(reversed(s))
