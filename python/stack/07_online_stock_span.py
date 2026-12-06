#https://leetcode.com/problems/online-stock-span/description/

class StockSpanner:

    def __init__(self):
        self.st = []

    def next(self, price: int) -> int:

        span = 1

        while self.st and self.st[-1][0] <= price:
            span += self.st.pop()[1]

        self.st.append((price, span))

        return span

stspanner = StockSpanner()
print(stspanner.next(100))  # return 1
print(stspanner.next(80))   # return 1
print(stspanner.next(60))   # return 1
print(stspanner.next(70))   # return 2
print(stspanner.next(60))   # return 1
print(stspanner.next(75))   # return 4
print(stspanner.next(85))   # return 6