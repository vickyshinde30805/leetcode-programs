#from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        '''freq=Counter(bulbs)
        ans=[]
        for key,value in freq.items():
            if value%2==1:
                ans.append(key)
        return sorted(ans)'''

        ans=set()
        for bulb in bulbs:
            if bulb in ans:
                ans.remove(bulb)
            else:
                ans.add(bulb)
        return sorted(ans)



        