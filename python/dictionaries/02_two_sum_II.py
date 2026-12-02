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