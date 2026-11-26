class Solution:
    def countDigitDivideNum(self,num:int)->int:
        temp = num
        count = 0
        while temp>0:
            remainder = temp%10
            if remainder !=0 and num % remainder == 0:
                count+=1
            temp//=10
        return count
    
sol = Solution()
result = sol.countDigitDivideNum(1248)
print(result)