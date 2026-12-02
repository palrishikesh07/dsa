class Solution:
    def removeDuplicate(self, nums:list[int])->int:
        n = len(nums)
        start = 1
        
        for i in range(1,n):
            # unique
            if nums[start - 1] != nums[i]:
                nums[start] = nums[i]
                start += 1
            
        return start
    
sol = Solution()
print(sol.removeDuplicate([1,1,2,2,3,0,4,5,6,6]))