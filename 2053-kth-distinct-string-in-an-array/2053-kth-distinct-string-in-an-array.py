
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = {}

        # Step 1: Count frequency of every string
        for s in arr:
            freq[s] = freq.get(s, 0) + 1

        # Step 2: Find the kth distinct string
        for s in arr:
            if freq[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""
