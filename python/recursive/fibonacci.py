class Solution:
    def fib(self, n:int)->int:
        # base case
        if n==0 or n==1:
            return n
        
        #recursive case
        return self.fib(n-1)+self.fib(n-2)

sol = Solution()
print(sol.fib(6))

# O(2^n) time complexity and O(n) space complexity due to the recursion stack.