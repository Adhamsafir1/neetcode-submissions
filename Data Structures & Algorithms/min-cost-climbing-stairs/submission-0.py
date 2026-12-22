class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = {}
        def dfs(i):
            if i<0:return 1e9
            if i<=1:return cost[i]
            if i in dp:return dp[i]
            dp[i] = cost[i]+ min(dfs(i-1),dfs(i-2))
            return dp[i]
        return min(dfs(n-1),dfs(n-2))