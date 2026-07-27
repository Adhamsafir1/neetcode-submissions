class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

        ans = []

        for num, count in freq[:k]:
            ans.append(num)

        return ans
        