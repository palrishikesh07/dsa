# https://leetcode.com/problems/squares-of-a-sorted-array/description

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        newList = []
        
        for i in range(n):
            square = nums[i] * nums[i]
            newList.append(square)
        
        return sorted(newList)        
        
        
        




nums = [-4, -1, 0, 3, 10]
sol = Solution()
print(sol.sortedSquares(nums))