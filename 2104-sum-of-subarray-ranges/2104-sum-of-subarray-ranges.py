class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_max(arr):

            n = len(arr)
            left = [-1] * n
            right = [n] * n
            stk = []
    
            for i in range(n):
                while stk and arr[stk[-1]] <= arr[i]:
                    stk.pop()
                left[i] = stk[-1] if stk else -1
                stk.append(i)
    
            stk = []
            for i in range(n - 1, -1, -1):
                while stk and arr[stk[-1]] < arr[i]:
                    stk.pop()
                right[i] = stk[-1] if stk else n
                stk.append(i)
            
            total = 0
            for i in range(n):
                total += arr[i] * (i - left[i]) * (right[i] - i)
            return total
        
        max_sum = sum_max(nums)
        min_sum = -sum_max([-x for x in nums])
        return max_sum - min_sum