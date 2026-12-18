class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        mem = {}

        def backtrack(start):
            if start == len(s):
                return True
            if start in mem:
                return mem[start]
            for w in wordDict:
                if s[start : start + len(w)] == w:
                    if backtrack(start + len(w)):
                        mem[start] = True
                        return True
            mem[start] = False
            return False

        return backtrack(0)
