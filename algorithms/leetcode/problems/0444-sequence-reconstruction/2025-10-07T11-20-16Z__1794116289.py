class Solution:
    def sequenceReconstruction(
        self, nums: List[int], sequences: List[List[int]]
    ) -> bool:
        adj = defaultdict(list)
        indeg = [0] * (len(nums) + 1)
        q = deque([])
        perm = []

        for subs in sequences:
            for i in range(1, len(subs)):
                adj[subs[i - 1]].append(subs[i])
                indeg[subs[i]] += 1

        for i in range(1, len(indeg)):
            if indeg[i] == 0:
                q.append(i)

        while q:
            if len(q) == 2:
                return False
            curr = q.popleft()
            perm.append(curr)
            for nei in adj[curr]:
                indeg[nei] -= 1
                if indeg[nei] == 0:
                    q.append(nei)
        return nums == perm
