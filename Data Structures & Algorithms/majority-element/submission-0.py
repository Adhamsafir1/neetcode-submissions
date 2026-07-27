class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dic = {}
        for i in nums:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        maxi = 0
        ans = None
        for i,j in dic.items():
            if j>maxi:
                maxi=j
                ans = i
        return ans
        