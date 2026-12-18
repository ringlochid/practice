class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        cous = Counter(s)
        cout = Counter(t)
        for k in cous:
            if cous[k] != cout[k]:
                return False
        return True
