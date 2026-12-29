class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        set_sum = sum(set(nums))
        dup = sum(nums) - set_sum
        miss = n * (n + 1) // 2 - set_sum
        return [dup, miss]