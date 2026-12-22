class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n==0:return 0
        if n<=3:
            return max(nums)
        dp1 = [0]*n
        dp1[1] = nums[1]
        dp1[2] = max(nums[2], nums[1])
        for i in range(3,n):
            take = nums[i]+dp1[i-2]
            not_take = dp1[i-1]
            dp1[i] = max(take,not_take)
        
        dp2 = [0]*n
        dp2[0] = nums[0]
        dp2[1] = max(nums[0], nums[1])
        for i in range(2,n-1):
            take = nums[i]+dp2[i-2]
            not_take = dp2[i-1]
            dp2[i] = max(take,not_take)
        
        return max(dp2[n-2],dp1[n-1])