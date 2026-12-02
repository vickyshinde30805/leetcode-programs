
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                px, py = py, px

            parent[py] = px

            if rank[px] == rank[py]:
                rank[px] += 1

        # Connect swappable indices
        for a, b in pairs:
            union(a, b)

        # Group indices by connected component
        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        # Sort characters within each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, ch in zip(indices, chars):
                result[i] = ch

        return ''.join(result)
