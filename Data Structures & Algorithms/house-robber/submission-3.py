class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n==0:return 0
        if n<=2:
            return max(nums)
        dp = [0]*n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2,n):
            take = nums[i]+dp[i-2]
            not_take = dp[i-1]
            dp[i] = max(take,not_take)
        
        return dp[n-1]
       