class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        m=float('-inf')
        for i in sentences:
            sent=i.split(" ")
            c=0
            for j in sent:
                c+=1
            if c>m:
                m=c
        return m