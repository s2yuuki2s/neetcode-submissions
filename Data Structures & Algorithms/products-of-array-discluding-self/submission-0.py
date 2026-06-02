class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        for i in range(len(nums)):
            result = 1
            for j in range(len(nums)):
                if j == i:
                    continue
                else:
                    result *= nums[j]
            res.append(result)
        return res