class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            parts, cur = 1, 0
            for x in nums:
                if cur + x > mid:
                    parts += 1
                    cur = x
                else:
                    cur += x
            if parts <= k:
                hi = mid
            else:
                lo = mid + 1
        return lo