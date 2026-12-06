#https://leetcode.com/problems/next-greater-element-i/submissions/2209880577/

class Solution:
    def nextGreaterElement(self, nums1: list[int], arr: list[int]) -> list[int]:

        n = len(arr)

        ans = {}
        st = []

        for i in range(n-1, -1, -1):

            while len(st) > 0 and st[-1] <= arr[i]:
                st.pop()

            if len(st) == 0:
                ans[arr[i]] = -1
            else:
                ans[arr[i]] = st[-1]

            st.append(arr[i])

        res = []

        for i in nums1:
            res.append(ans[i])

        return res