class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        def check(s):
            bal = 0
            for c in s:
                if c == '(':
                    bal += 1
                elif c == ')':
                    if bal == 0:
                        return False
                    bal -= 1
            return bal == 0

        queue = deque([s])
        seen = set([s])
        res = []
        issolved = False

        while queue:
            curr = queue.popleft()
            if check(curr):
                issolved = True
                res.append(curr)
            if issolved:
                   continue
            for i, c in enumerate(curr):
                if c in "()":
                    nxt = curr[:i] + curr[i+1:]
                    if nxt not in seen:
                        queue.append(nxt)
                        seen.add(nxt)
        return res if res else [""]
