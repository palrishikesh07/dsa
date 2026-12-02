class Solution:
    def reverseWods(self,s:str)->str:
        # s= s.strip()
        # s= s.split(" ")
        # s.reverse()
        # return " ".join(s)

        # Whithout in-built functions
        s= s.strip()
        words=[]
        word=""
        for i in range(len(s)):
            if s[i]!=" ":
                word+=s[i]
            else:
                if word!="":
                    words.append(word)
                    word=""
        # extra check for the last word
        if word!="":
            words.append(word)
        words.reverse()
        return " ".join(words)
        
        
sol = Solution()
print(sol.reverseWods("  hello world  "))