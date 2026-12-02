class Solution:
    def maximumWealth(self,accounts:list[list[int]])->int:
        ans = 0
        for account in accounts:
            ans = max(ans,sum(account))
        return ans

sol = Solution()
print(sol.maximumWealth([[1,2,3],[3,2,1],[4,5,6]]))
