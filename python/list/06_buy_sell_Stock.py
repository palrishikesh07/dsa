class Solution:
    def maxProfit(self, prices:list[int])->int:
        n = len(prices)

        min_price = prices[0]
        max_profit = 0

        for i in range(1,n):
            current_profit = prices[i] - min_price
            if current_profit > max_profit:
                max_profit = current_profit
            min_price = min(min_price, prices[i])
        return max_profit

sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))