class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        dic = {cs : ct for cs, ct in zip(s,t)}
        visited = set()
        com = ""
        for c in s:
            if (c not in visited) and (dic[c] in com):
                return False
            visited.add(c)
            com += dic[c]
        return com == t