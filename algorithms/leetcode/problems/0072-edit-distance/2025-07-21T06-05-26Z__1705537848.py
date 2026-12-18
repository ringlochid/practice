class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        mem = {}
        l1 = len(word1)
        l2 = len(word2)
        word1_list = list(word1)
        word2_list = list(word2)

        def edit_distance(p1, p2):
            if p1 == l1 and p2 == l2:
                return 0
            if p2 == l2:
                return l1 - p1
            if p1 == l1:
                return l2 - p2
            if (p1, p2) in mem:
                return mem[(p1, p2)]
            if word1_list[p1] == word2_list[p2]:
                mem[(p1, p2)] = edit_distance(p1 + 1, p2 + 1)
            else:
                mem[(p1, p2)] = 1 + min(
                    edit_distance(p1 + 1, p2 + 1),
                    edit_distance(p1, p2 + 1),
                    edit_distance(p1 + 1, p2),
                )
            return mem[(p1, p2)]

        return edit_distance(0, 0)
