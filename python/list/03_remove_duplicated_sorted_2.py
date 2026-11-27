class Solution:
    def removeDuplicateWith2Values(self, nums: list[int]) -> int:
        n = len(nums)

        if n <= 2:
            return n

        start = 2
        for i in range(2, n):
            if nums[start - 2] != nums[i]:
                nums[start] = nums[i]
                start += 1

        return start


sol = Solution()
print(sol.removeDuplicateWith2Values([1, 1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6, 7, 8, 8, 9, 9]))
