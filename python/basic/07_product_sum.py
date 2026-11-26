class Solution:
    def subtractProductAndSum(self,n: int)->int:
        temp = n
        sum_=0
        product =1
        
        while temp >0:
            remainder = temp%10
            sum_ += remainder
            product *= remainder
            temp//=10
        return product - sum_   
    
    

sol = Solution()
result = sol.subtractProductAndSum(234)
print(result)
