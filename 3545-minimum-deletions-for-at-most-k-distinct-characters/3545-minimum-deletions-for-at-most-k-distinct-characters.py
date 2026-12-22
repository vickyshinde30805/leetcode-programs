
from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        frequencies = sorted(freq.values())

        remove = max(0, len(frequencies) - k)

        return sum(frequencies[:remove])
