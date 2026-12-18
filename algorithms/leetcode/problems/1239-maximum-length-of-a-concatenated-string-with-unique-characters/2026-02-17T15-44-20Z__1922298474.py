class Solution:
    def maxLength(self, arr: List[str]) -> int:
        res = 0
        visited = [False for i in range(26)]
        prev = visited.copy()
        curr = 0
        n = len(arr)

        def add_helper(s):
            nonlocal prev
            nonlocal visited
            for c in s:
                if prev[ord(c) - 97]:
                    prev = visited.copy()
                    return False
                prev[ord(c) - 97] = True
            visited = prev.copy()
            return True

        def del_helper(s):
            nonlocal prev
            for c in s:
                visited[ord(c) - 97] = False
            prev = visited.copy()
            return

        def backtracking(idx):
            nonlocal curr
            nonlocal res
            if idx >= n:
                return
            for i in range(idx, n):
                if not add_helper(arr[i]):
                    continue
                curr += len(arr[i])
                res = max(curr, res)
                backtracking(i + 1)
                curr -= len(arr[i])
                del_helper(arr[i])
            return
        backtracking(0)
        return res
            