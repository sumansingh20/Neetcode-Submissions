class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False

        n = len(nums)
        full = (1 << n) - 1
        vis = [False] * (1 << n)

        def dfs(mask, cur):
            if mask == full:
                return True
            if vis[mask]:
                return False
            vis[mask] = True

            for i in range(n):
                if mask & (1 << i):
                    continue
                if i > 0 and nums[i] == nums[i - 1]:
                    if not (mask & (1 << (i - 1))):
                        continue
                if cur + nums[i] > target:
                    continue
                nxt = cur + nums[i]
                if nxt == target:
                    nxt = 0
                if dfs(mask | (1 << i), nxt):
                    return True
                if cur == 0:
                    break
            return False
        return dfs(0, 0)