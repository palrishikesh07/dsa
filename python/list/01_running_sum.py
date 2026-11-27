class Solution:
    def runningSum(self,nums:list[int])->list[int]:
        n = len(nums)
        
        ans=[]
        ans.append(nums[0])
        
        for i in range(1,n):
            x = ans[i-1] + nums[i]
            ans.append(x)
        
        return ans
    
sol = Solution()

print(sol.runningSum([1,2,3,4]))