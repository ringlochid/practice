class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        p1 = 0
        p2 = len(s) - 1
        while p2 > p1:
            s[p2], s[p1] = s[p1], s[p2]
            p2 -= 1
            p1 += 1
        return