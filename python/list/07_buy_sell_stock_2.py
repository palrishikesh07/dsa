class Solution:
    def maxProfit(self, prices: list[int])->int:
        n = len(prices)
        profit = 0
        for i in range(n-1):
            if prices[i+1] > prices[i]:
                profit += prices[i+1] - prices[i]
        return profit

sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))