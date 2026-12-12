
from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)

        # Maximum absolute product of two elements
        pair = max(
            abs(nums[0] * nums[1]),
            abs(nums[0] * nums[-1]),
            abs(nums[-2] * nums[-1])
        )

        # Replace one element and include it in the product
        ans = pair * 100000

        # Replace an element outside the selected three
        if n >= 4:
            original = max(
                nums[0] * nums[1] * nums[-1],
                nums[0] * nums[-2] * nums[-1],
                nums[-3] * nums[-2] * nums[-1]
            )
            ans = max(ans, original)

        return ans
