class Solution:
    def gcd(self,a:int,b:int)->int:
        if b==0:
            return a
        return self.gcd(b,a%b)
    
sol = Solution()
print(sol.gcd(15,55))
