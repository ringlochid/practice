from typing import List
import math, copy

class Solution:
    def minAbbreviation(self, target: str, dictionary: List[str]) -> str:
        n = len(target)
        # consider only words with the same length
        same = [w for w in dictionary if len(w) == n]
        if not same:
            return str(n)

        shortest = math.inf
        res_list = [False] * n
        division = [False] * n

        # degree[i] == number of positions (kept chars) where same[i] differs from target so far
        degree = [0] * len(same)
        pending = set(range(len(same)))  # words that still could conflict (degree==0)

        def backtrack(idx: int, currlen: int, in_num: bool):
            nonlocal shortest, res_list

            # prune
            if currlen >= shortest:
                return

            if idx == n:
                # valid only if every dict word differs at some kept position
                if not pending:
                    shortest = currlen
                    res_list = division[:]
                return

            # Option 1: abbreviate this position (don't keep the char)
            division[idx] = False
            # length increases only if starting a new number run
            backtrack(idx + 1, currlen + (0 if in_num else 1), True)

            # Option 2: keep this character
            division[idx] = True
            changed = []  # track which indices we incremented
            for i in list(pending) if pending else range(len(same)):
                # Only words with degree==0 matter for pending; but we can update all
                if same[i][idx] != target[idx]:
                    degree[i] += 1
                    if degree[i] == 1 and i in pending:
                        pending.remove(i)
                    changed.append(i)

            backtrack(idx + 1, currlen + 1, False)

            # revert mutations
            for i in changed:
                degree[i] -= 1
                if degree[i] == 0:
                    pending.add(i)

        backtrack(0, 0, False)

        # build result string from res_list
        res = []
        i = 0
        while i < n:
            if not res_list[i]:
                j = i
                while j < n and not res_list[j]:
                    j += 1
                res.append(str(j - i))
                i = j
            else:
                res.append(target[i])
                i += 1
        return "".join(res)
