#https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/
#Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)
        start = 0
        
        for i in range(1,n):
            
            if nums[start] == nums[i]:
                continue

            start +=1
            nums[start]= nums[i]
            
        return start+1
            
        
        
        
        
sol = Solution()
nums = [1, 1, 2, 2]
out_put_length = sol.removeDuplicates(nums)

print(nums[:out_put_length])