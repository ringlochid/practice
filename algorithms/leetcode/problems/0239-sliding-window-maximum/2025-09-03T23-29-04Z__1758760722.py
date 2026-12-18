class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = deque([])
        res = []

        for i in range(len(nums)):
            if queue:
                while queue and nums[i] > nums[queue[-1]]:
                    queue.pop()
            queue.append(i)
            while queue[0] < i - k + 1:
                queue.popleft()
            if i >= k - 1:
                res.append(nums[queue[0]])
        return res
                