
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic  = {}
        for i in range(len(nums)):
            dic[nums[i]] = i

        for i in range(len(nums)):
            com = target - nums[i]
            if com in dic and dic[com] != i:
                return [i ,dic[com]]
        return []
        