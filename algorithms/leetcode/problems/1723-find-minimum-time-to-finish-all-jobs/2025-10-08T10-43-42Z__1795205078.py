class Solution:
    def minimumTimeRequired(self, jobs: List[int], k: int) -> int:
        n = len(jobs)
        jobs.sort(reverse=True)

        loads = [0] * k
        for t in jobs:
            loads.sort()
            loads[0] += t
        mintime = max(loads)

        worktime = [0] * k

        lower_bound = max(max(jobs), (sum(jobs) + k - 1) // k)
        mintime = max(lower_bound, mintime)

        def dfs(idx: int, currmax: int):
            nonlocal mintime
            if currmax >= mintime:
                return
            if idx == n:
                mintime = currmax
                return

            seen = set()
            t = jobs[idx]
            for i in range(k):
                if worktime[i] in seen:
                    continue
                seen.add(worktime[i])

                if worktime[i] + t >= mintime:
                    continue

                worktime[i] += t
                dfs(idx + 1, max(currmax, worktime[i]))
                worktime[i] -= t

                if worktime[i] == 0:
                    break

        dfs(0, 0)
        return mintime
