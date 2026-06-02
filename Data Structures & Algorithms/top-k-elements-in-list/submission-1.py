class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        nums_counter = Counter(nums)
        return [key for key, value in nums_counter.most_common(k)]
         