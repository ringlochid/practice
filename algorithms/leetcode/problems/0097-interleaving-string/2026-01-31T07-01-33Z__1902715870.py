class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1, n2, n3 = len(s1), len(s2), len(s3)
        if n3 != n1 + n2:
            return False
        
        @cache
        def dfs(p1, p2, p3):
            if p3 == n3:
                return True
            if p1 < n1 and s1[p1] == s3[p3]:
                if dfs(p1 + 1, p2, p3 + 1):
                    return True
            if p2 < n2 and s2[p2] == s3[p3]:
                if dfs(p1, p2 + 1, p3 + 1):
                    return True
            return False
        
        return dfs(0, 0, 0)