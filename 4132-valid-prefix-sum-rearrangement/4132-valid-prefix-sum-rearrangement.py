class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:

        if sum(nums) == k:
            return []

        nums.sort()

        curr_sum = 0

        for i in range(len(nums)):
            curr_sum += nums[i]

            if curr_sum == k:

                if nums[i] < nums[-1]:
                    nums[i], nums[-1] = nums[-1], nums[i]
                    return nums

                elif nums[0] < nums[-1]:
                    nums[0], nums[-1] = nums[-1], nums[0]
                    return nums

                else:
                    return []

        return nums
        