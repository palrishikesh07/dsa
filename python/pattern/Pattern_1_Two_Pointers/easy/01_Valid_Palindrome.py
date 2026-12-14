#https://leetcode.com/problems/valid-palindrome/description/
class Solution:
    def isPalindrome(self, s: str) -> bool:
        forward=""
        reverse=""
        
        # Build cleaned string from left to right
        for char in s:
            if char.isalnum():
                forward +=char.lower()
        
        # Build cleaned string from right to left
        for i in range(len(s)-1,-1,-1):
            if s[i].isalnum():
                reverse +=s[i].lower()

        return forward == reverse        
        




sol = Solution()

print(sol.isPalindrome("A man, a plan, a canal: Panama"))