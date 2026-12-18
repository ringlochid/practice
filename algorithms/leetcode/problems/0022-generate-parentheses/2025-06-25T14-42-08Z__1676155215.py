class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(left: int, right: int, path: str):
            if len(path) == 2 * n:
                res.append(path)
                return
            if left < n:
                backtrack(left + 1, right, path + "(")
            if right < left:
                backtrack(left, right + 1, path + ")")

        backtrack(0, 0, "")
        return res