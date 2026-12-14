class Solution:
    def twoSum(self,nums:list[int], target:int)->list[int]:
        n = len(nums)
        dict1={}

        for i in range(n):
            remaining = target - nums[i]
            if remaining in dict1:
                return [dict1[remaining],i]            
            else:
                dict1[nums[i]] = i

# sol = Solution()
# print(sol.twoSum([2,7,0,9,12],9))




class SolutionPracitse1:
    def twoSum(self, nums:list[int],target:int)->list[int]:
        n = len(nums)
        dict1={}
        for i in range(n):
            remaining = target - nums[i]
            if remaining in dict1:
                return [dict1[remaining],i]
            else:
                dict1[nums[i]] = i

sol1 = SolutionPracitse1()


print(sol1.twoSum([2,7,0,9,12],21))