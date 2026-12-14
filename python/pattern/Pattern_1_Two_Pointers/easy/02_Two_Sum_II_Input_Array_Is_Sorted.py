# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        
        left = 0
        right = n-1
        
        while left < right:
            sumValue = numbers[left] + numbers[right]
            if sumValue < target:
                left +=1
            elif sumValue > target:
                right -=1
            else:
                return [left+1,right+1]
        
        return []
    
    

            