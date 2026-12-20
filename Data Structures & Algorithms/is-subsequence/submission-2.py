class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        p = 0
        for letter in t:
            if p >= len(s):
                return True
            if s[p] == letter:
                p+=1
        return p == len(s)



  