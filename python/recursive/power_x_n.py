class Solution:
    def findPow(self,x,n):
         # Base case:
        # Any number raised to power 0 is 1
        if n ==0:
            return 1
        
        # Recursive call:
        # Calculate x^(n//2) only once
        a = self.findPow(x,n//2)
        
         # If n is even:
        # x^n = x^(n//2) * x^(n//2)
        if n %2 ==0:
            return a*a
        
        # If n is odd:
        # x^n = x^(n//2) * x^(n//2) * x
        else:
            return a*a*x
        
    def myPow(self,x:float,n:int)->float:
         # If exponent is positive or zero
        if n>=0:
             return self.findPow(x,n)
         
        # If exponent is negative:
        # x^(-n) = 1 / x^n
        else:
            return 1/self.findPow(x,-n)
        
        
sol = Solution()

print(sol.myPow(2.0, 10))   # 1024.0
print(sol.myPow(2.0, -2))   # 0.25
print(sol.myPow(2.0, 5))    # 32.0