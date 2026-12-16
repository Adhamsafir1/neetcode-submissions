class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = 1
        zero = 0
        for i in nums:
            if i==0:
                zero+=1
            else:
                ans*=i
        if zero>=2:
            return [0]*n
        elif zero==1:
            for i in range(n):
                if nums[i]==0:nums[i]=ans
                else:nums[i]=0
            return nums
        else:
            l = [ans]*n
            for i in range(n):
                l[i]//=nums[i]
            return l
            



        