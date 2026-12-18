class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        s = list(accumulate(cost, initial=0))
        f = [0] * (n + 1)
        for i, sum_num in enumerate(accumulate(nums), 1):
            f[i] = min(
                f[j] + sum_num * (s[i] - s[j]) + k * (s[n] - s[j])
                for j in range(i)
            )
        return f[n]