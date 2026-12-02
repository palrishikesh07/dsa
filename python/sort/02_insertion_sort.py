class Solution:
    def sortArray(self, nums:list[int])->list[int]:
        n = len(nums)
        for i in range(1,n):
            numValue = nums[i]
            j = i-1
            while nums[j]>numValue and j>=0:
                nums[j+1] = nums[j]
                j-=1
            # Replace numValue
            nums[j+1] = numValue
        return nums

sol = Solution()

print(sol.sortArray([5,2,3,1]))