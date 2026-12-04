class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        e=len(s)-1
        while(i<=e):
            if s[i]==s[e]:
                return i
            else:
                i+=1
                e-=1
        return -1