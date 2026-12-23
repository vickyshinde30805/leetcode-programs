
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = 0
        current = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            # New substrings ending at index i
            current += i - last[idx]

            # Update last occurrence
            last[idx] = i

            # Add appeal of all substrings ending here
            total += current

        return total
