class Solution:
    def maxSumTrionic(self, nums: List[int]) -> int:
        INF = math.inf # or use a long int in c
        res = -INF
        mono_trend = []
        l, r = 0, 0
        curr_trend = 2  # 0 = increase 1 = decrease 2 = unknown

        for i in range(len(nums)):
            r = i
            if i == len(nums) - 1:
                if curr_trend != 2:
                    mono_trend.append((l, r, curr_trend))
                break
            nxt_trend = 2
            if nums[i] > nums[i + 1]:
                nxt_trend = 1
            elif nums[i] < nums[i + 1]:
                nxt_trend = 0
            if curr_trend != 2 and curr_trend != nxt_trend:
                mono_trend.append((l, r, curr_trend))
            if nxt_trend != curr_trend:
                l = i
            curr_trend = nxt_trend

        k = len(mono_trend)
        best_h = [-INF] * k
        best_t = [-INF] * k

        for i in range(k):
            curr_l, curr_r, curr_t = mono_trend[i]
            if curr_t != 0:
                continue
            curr_mx = -INF
            curr_mn = INF
            curr_sum = 0
            for j in range(curr_l, curr_r + 1):
                curr_sum += nums[j]
                if j > curr_l:
                    curr_mx = max(curr_mx, curr_sum)
                if j < curr_r - 1:
                    curr_mn = min(curr_mn, curr_sum)
            best_h[i] = max(nums[curr_l] + nums[curr_l + 1], curr_mx)
            best_t[i] = max(nums[curr_r] + nums[curr_r - 1], curr_sum - min(0, curr_mn))

        for i in range(1, k - 1):
            curr_l, curr_r, curr_t = mono_trend[i]
            if curr_t != 1:
                continue
            if (
                not (mono_trend[i - 1][2] == mono_trend[i + 1][2] == 0)
                or not curr_l == mono_trend[i - 1][1]
                or not curr_r == mono_trend[i + 1][0]
            ):
                continue
            if curr_l + 1 >= curr_r:
                res = max(res, best_t[i - 1] + best_h[i + 1])
            else:
                res = max(res, sum(nums[curr_l + 1:curr_r]) + best_t[i - 1] + best_h[i + 1])

        return res
