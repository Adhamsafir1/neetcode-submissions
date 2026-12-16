class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums = list(set(nums))
        nums = sorted(nums)
        print(nums)
        if not nums:
            return 0

        n = len(nums)
        maxi = 1
        count = 1
        for i in range(1,n):
            if nums[i-1]+1 == nums[i]:
                count+=1
            else:
                maxi = max(maxi,count)
                count = 1
        maxi = max(maxi,count)
        return maxi
            

        