# https://leetcode.com/problems/move-zeroes/description/
# Note that you must do this in-place without making a copy of the array.
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)
        start = 0
        
        for i in range(n):
            
            if nums[i]!=0:
                temp = nums[start]
                
                nums[start] = nums[i]  # this is important
                
                nums[i] = temp
                start +=1
        
        
        print(nums)
                
        
        
        


nums = [0, 1, 0, 3, 12]
sol = Solution()
sol.moveZeroes(nums)