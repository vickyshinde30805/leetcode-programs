class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sumSubarrayMax():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] < nums[i]):
                    j = stack.pop()
                    left = j - (stack[-1] if stack else -1)
                    right = i - j
                    total += nums[j] * left * right

                stack.append(i)

            return total

        def sumSubarrayMin():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] > nums[i]):
                    j = stack.pop()
                    left = j - (stack[-1] if stack else -1)
                    right = i - j
                    total += nums[j] * left * right

                stack.append(i)

            return total

        return sumSubarrayMax() - sumSubarrayMin()