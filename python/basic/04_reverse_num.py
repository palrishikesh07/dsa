class Solution:
    def reverse_num(self, num:int)->int:
        ans = 0
        while num>0:
            ans = ans*10 + num%10
            num//=10
        return ans

sol = Solution()
result = sol.reverse_num(12345)
print(result)