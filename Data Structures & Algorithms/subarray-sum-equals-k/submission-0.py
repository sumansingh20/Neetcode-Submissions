class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts = {0: 1}
        curr = 0
        ans = 0

        for x in nums:
            curr += x
            if curr - k in counts:
                ans += counts[curr - k]
            counts[curr] = counts.get(curr, 0) + 1
        return ans