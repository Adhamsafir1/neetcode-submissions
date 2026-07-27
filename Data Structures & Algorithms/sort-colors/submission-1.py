class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        l = 0
        for i in range(n):
            if nums[i]==0:
                nums[l],nums[i] = nums[i],nums[l]
                l+=1
        
        r = n-1
        for j in range(n-1,-1,-1):
            if nums[j]==2:
                nums[r],nums[j] = nums[j],nums[r]
                r-=1
        return nums

        