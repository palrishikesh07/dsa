class Solution:
    def gcd(self, a: int, b: int) -> int:
        if b == 0:
            return a
        return self.gcd(b, a % b)

    def lcm(self,a:int,b:int)->int:
        if a == 0 or b==0:
            return 0
        
        return abs(a*b) // self.gcd(abs(a),abs(b))
    

    
sol = Solution()
print(sol.gcd(15, 55))  # 5
print(sol.lcm(15, 55))  # 165
