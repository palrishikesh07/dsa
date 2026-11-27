class Solution:
    def powerOfThree(self,n:int)->int:
        #base
        if n <= 0:
            return False
        if n == 1:
            return True
         # If not divisible by 3
        if n %3 !=0:
            return False

        # recusive
        return self.powerOfThree(n//3)
    
sol = Solution()
print(sol.powerOfThree(27))
print(sol.powerOfThree(20))
print(sol.powerOfThree(9))