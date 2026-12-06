class Solution:
    def addDigits(self, num: int) -> int:
        num = [int(digit) for digit in str(num)]
        n = len(num)

        while n:
            total = 0
            for i in range(n):
                total +=num[i]
            
            if total > 9:
                num = [int(dig) for dig in str(total)]
            else:
                return total


sol = Solution()
print(sol.addDigits(29))
