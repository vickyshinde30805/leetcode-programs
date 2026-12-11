
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        # Maximum matched characters without replacement
        dp0 = 0

        # Maximum matched characters with one replacement
        dp1 = -1

        for ch in t:
            old0 = dp0
            old1 = dp1

            # Match without using replacement
            if old0 < n and s[old0] == ch:
                dp0 = old0 + 1

            # Match using an already-used replacement
            if old1 >= 0 and old1 < n and s[old1] == ch:
                dp1 = max(dp1, old1 + 1)

            # Use the replacement now
            if old0 < n and s[old0] != ch:
                dp1 = max(dp1, old0 + 1)

        return dp0 == n or dp1 == n
