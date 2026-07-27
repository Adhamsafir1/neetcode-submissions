from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = defaultdict(list)
        n = len(nums)
        for i in range(n):
            dic[nums[i]].append(i)

        for i in range(n):
            a = target - nums[i]
            if a in dic:
                for j in dic[a]:
                    if i!=j:
                        return [i,j]

        