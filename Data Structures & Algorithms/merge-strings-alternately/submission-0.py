class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p1 = 0 
        p2 = 0
        merged = ""
        while p1 < len(word1) and p2 < len(word2):
            merged = merged + word1[p1] + word2[p2]
            p1+=1
            p2+=1
        

        if len(word1) >  len(word2):
            merged+=word1[p1:]
        elif len(word2) > len(word1):
            merged+=word2[p2:]
        
        return merged


