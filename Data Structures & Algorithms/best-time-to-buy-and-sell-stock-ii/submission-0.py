from functools import lru_cache

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        @lru_cache(None)
        def dfs(idx, buy):
            if idx == n:
                return 0

            if buy:
                take = -prices[idx] + dfs(idx + 1, 0)
                skip = dfs(idx + 1, 1)
                return max(take, skip)
            else:
                sell = prices[idx] + dfs(idx + 1, 1)
                hold = dfs(idx + 1, 0)
                return max(sell, hold)

        return dfs(0, 1)