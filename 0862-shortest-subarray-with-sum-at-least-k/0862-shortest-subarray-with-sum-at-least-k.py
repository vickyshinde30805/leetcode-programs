class Solution:
    def shortestSubarray(self, nums: list[int], k: int) -> int:
        n=len(nums)
        prifix=[0]*(n+1)
        for i in range(n):
            prifix[i+1]=prifix[i]+nums[i]

        q=deque()
        ans=n+1

        for   i  in range(n+1):
            while q and prifix[i]-prifix[q[0]]>=k:
            
                ans=min(ans,i-q.popleft())

            while q and prifix[i]<=prifix[q[-1]]:
                q.pop()
            
            q.append(i)

        return ans if ans<=n else -1
        