from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)

        pre = 0
        suf = total

        best_idx = 0
        best_diff = float("inf")

        for i, x in enumerate(nums):
            pre += x
            suf -= x

            left_avg = pre // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = suf // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < best_diff:
                best_diff = diff
                best_idx = i

        return best_idx