from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        min1, min2 = nums[0], nums[1]
        max2, max1 = nums[-2], nums[-1]
        bound = 10**5

        return max(
            min1 * min2 * bound,
            max2 * max1 * bound,
            min1 * max1 * -bound,
        )