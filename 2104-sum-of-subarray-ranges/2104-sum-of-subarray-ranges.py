class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_min(arr):
            total = 0
            n = len(arr)
            for i in range(n):
                cur = arr[i]
                for j in range(i, n):
                    cur = min(cur, arr[j])
                    total += cur
            return total
        
        max_sum = -sum_min([-x for x in nums])
        min_sum = sum_min(nums)
        return max_sum - min_sum