class Solution:
    def lengthOfLastWord(self,s:str)->int:
        s = s.strip()
        n = len(s)
        
        i = -1
        while i >=-n and s[i]!=" ":
            i-=1
        return n+i+1
    
sol = Solution()
print(sol.lengthOfLastWord("   fly me   to   the moon  "))