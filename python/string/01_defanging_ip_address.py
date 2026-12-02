class Solution:
    def defangIPaddr(self, address: str) -> str:
        # return address.replace('.', '[.]')

        ans = ""
        for i in address:
            if i!=".":
                ans+=i
            else:
                ans+="[.]"
        return ans

sol = Solution()
print(sol.defangIPaddr("1.1.1.1"))