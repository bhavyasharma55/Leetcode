class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        def sort(l, r):  # works on nums[l:r]
            if r - l <= 1:
                return 0
            m = (l + r) // 2
            count = sort(l, m) + sort(m, r)

            j = m
            for i in range(l, m):
                while j < r and nums[i] > 2 * nums[j]:
                    j += 1
                count += j - m

            nums[l:r] = sorted(nums[l:r])  # merge step
            return count

        return sort(0, len(nums))