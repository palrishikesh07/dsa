#https://leetcode.com/problems/next-greater-element-ii/description/

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:

        n = len(nums)

        ans = [-1] * n
        st = []

        for i in range(2 * n - 1, -1, -1):

            idx = i % n

            while st and st[-1] <= nums[idx]:
                st.pop()

            if i < n:
                if st:
                    ans[idx] = st[-1]

            st.append(nums[idx])

        return ans