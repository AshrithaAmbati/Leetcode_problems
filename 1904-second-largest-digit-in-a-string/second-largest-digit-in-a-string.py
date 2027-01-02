class Solution:
    def secondHighest(self, s: str) -> int:
        d=[]
        for i in s:
            if i.isdigit():
                d.append(int(i))
        m=-1
        sm=m
        for i  in d:
            if i>m:
                sm=m
                m=i
            elif i < m and i > sm:
                sm = i
       
        return sm
