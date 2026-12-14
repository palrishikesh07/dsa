# if array/list is sorted
class Solution:
    def twoSum(self,nums:list[int],target:int)->list[int]:
        left = 0
        right= len(nums)-1

        while left < right:
            sum= nums[left]+nums[right]
            if sum == target:
                return [left+1,right+1]
            elif sum > target:
                right-=1
            else:
                left+=1
        return []

sol = Solution()
print(sol.twoSum([2,7,9,12],9))


class Solution1:
    def twoSum(self,nums:list[int],target:int)->list[int]:
        n = len(nums)
        left = 0
        right = n-1
        
        while left < right:
            sum = nums[left] + nums[right]
            if sum > target:
                right-=1
            elif sum < target:
                left+=1
            else:
                return [left,right]
        
        return []
    
    


sol = Solution1()
print(sol.twoSum([2,7,9,12],9))