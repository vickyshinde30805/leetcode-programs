
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n = len(s)
        m = len(sub)

        # Store allowed replacements
        allowed = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True

        # Check every possible substring
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j] and not allowed[ord(sub[j])][ord(s[i + j])]:
                    match = False
                    break

            if match:
                return True

        return False
