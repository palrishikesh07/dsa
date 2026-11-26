class Solution:
    def countOdds(self, low: int, high:int)->int:
        return (high + 1)//2 - (low//2)
    

sol = Solution()
result = sol.countOdds(10,100)
print(result)