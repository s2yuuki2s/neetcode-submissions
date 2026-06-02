class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        num_counter = Counter(nums)
        
        freq = [[] for _ in range(len(nums) + 1)]
        for key, value in num_counter.items():
            freq[value].append(key)

        ans = []
        for arr in reversed(freq):
            if len(arr) > 0:
                ans += arr
            if len(ans) >= k:  
                return ans[:k]
        
        return ans


         