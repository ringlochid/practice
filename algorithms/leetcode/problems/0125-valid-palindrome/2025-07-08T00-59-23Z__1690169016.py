class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = filter(lambda c : c.isalnum(), s)
        lower = map(lambda c : c.lower(), chars)
        lower = list(lower)
        rev = lower[::-1]
        return rev == lower