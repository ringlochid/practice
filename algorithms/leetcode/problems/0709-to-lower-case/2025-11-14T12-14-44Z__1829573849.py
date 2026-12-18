class Solution:
    def toLowerCase(self, s: str) -> str:
        res = [c if ord(c) < 65 or ord(c) > 90 else chr(ord(c) + 32) for c in s]
        return "".join(res)