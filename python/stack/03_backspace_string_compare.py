#https://leetcode.com/problems/backspace-string-compare/description/

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        st1 = []
        st2 = []

        for ch1 in list(s):
            if ch1 != "#":
                st1.append(ch1)
            else:
                if len(st1):
                    st1.pop()
        
        for ch2 in list(t):
            if ch2 != "#":
                st2.append(ch2)
            else:
                if len(st2):
                    st2.pop()
        
        if len(st1) != len(st2):
            return False
        
        for i in range(len(st1)):
            if st1[i] != st2[i]:
                return False
        
        return True