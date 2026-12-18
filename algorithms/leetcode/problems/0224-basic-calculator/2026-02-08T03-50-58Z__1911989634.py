class Solution:
    def calculate(self, s: str) -> int:
        num_count = defaultdict(int)
        num_visited = set()
        digits = set(str(i) for i in range(10))

        neg_sign_hir = False
        neg_sign_curr = False
        sign_change_stack = []

        n = len(s)
        digital_offset = 0

        for i in range(n):
            if digital_offset > 0:
                digital_offset -= 1
                continue
            curr = s[i]
            if curr == '-':
                neg_sign_curr = True
            elif curr == '(':
                sign_change_stack.append((curr, neg_sign_curr))
                if neg_sign_curr:
                    neg_sign_curr = not neg_sign_curr
                    neg_sign_hir = not neg_sign_hir
            elif curr == ')':
                if sign_change_stack and sign_change_stack[-1][0] == '(':
                    _, prev_sign = sign_change_stack.pop()
                    neg_sign_hir = not neg_sign_hir if prev_sign else neg_sign_hir
            elif curr == '+' or curr == ' ':
                continue
            else:
                if curr not in digits:
                    raise Error('error')
                nxt_idx = i + 1
                while nxt_idx < n and s[nxt_idx] in digits:
                    curr += s[nxt_idx]
                    nxt_idx += 1
                    digital_offset += 1
                signed_mul = -1 if neg_sign_hir ^ neg_sign_curr else 1
                if neg_sign_curr:
                    neg_sign_curr = not neg_sign_curr
                num_visited.add(int(curr))
                num_count[int(curr)] += signed_mul

        res = 0
        for n in num_visited:
            res += n * num_count[n]

        return res

                
            