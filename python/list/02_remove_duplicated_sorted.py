class Solution:
    def removeDuplicate(self, nums:list[int])->int:
        n = len(nums)
        start = 0
        
        for i in range(1,n):
            # unique
            if nums[start] != nums[i]:
                start +=1
                nums[start]=nums[i]
            
        return start+1
    
sol = Solution()
print(sol.removeDuplicate([1,1,2,2,3,0,4,5,6,6]))