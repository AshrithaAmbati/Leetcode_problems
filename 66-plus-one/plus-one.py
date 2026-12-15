class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        s=""
        for i in digits:
            s+=str(i)
        s=int(s)+1
        l=[]
        for i in str(s):
            l.append(int(i))
        return l


