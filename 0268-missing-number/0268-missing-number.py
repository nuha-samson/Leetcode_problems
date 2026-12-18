class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        r = len(nums)
        for i in range(len(nums)):
            r ^= i ^ nums[i]
        return r