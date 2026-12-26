from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq=Counter(bulbs)
        ans=[]
        for key,value in freq.items():
            if value%2==1:
                ans.append(key)
        return sorted(ans)

        