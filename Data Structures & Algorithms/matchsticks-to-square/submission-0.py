class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if len(matchsticks) < 4 or total % 4 != 0:
            return False

        side = total // 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > side:
            return False

        n = len(matchsticks)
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
                if i > 0 and matchsticks[i] == matchsticks[i - 1]:
                    if not (mask & (1 << (i - 1))):
                        continue
                if cur + matchsticks[i] > side:
                    continue

                nxt = cur + matchsticks[i]
                if nxt == side:
                    nxt = 0
                if dfs(mask | (1 << i), nxt):
                    return True
                if cur == 0:
                    break

            return False
        return dfs(0, 0)