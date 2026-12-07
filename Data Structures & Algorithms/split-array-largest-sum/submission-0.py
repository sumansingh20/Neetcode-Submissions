class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)

        while low < high:
            mid = (low + high) // 2
            parts = 1
            cur = 0

            for num in nums:
                if cur + num > mid:
                    parts += 1
                    cur = num
                else:
                    cur += num

            if parts <= k:
                high = mid
            else:
                low = mid + 1

        return low