
from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}

        # Store each number's index
        for i, num in enumerate(nums):
            pos[num] = i

        # Apply all replacement operations
        for old, new in operations:
            idx = pos[old]

            nums[idx] = new

            pos[new] = idx
            del pos[old]

        return nums
