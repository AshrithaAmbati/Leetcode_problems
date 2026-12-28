class Solution:
    def isValid(self, s: str) -> bool:
        l=[]
        for i in s:
            if i=="(" or i=="[" or i=="{":
                l.append(i)
            else:
                if not l:
                    return False
                if i==")" and  l[-1]=="(":
                    l.pop()
                elif i=="]" and l[-1]=="[":
                    l.pop()
                elif i=="}" and l[-1]=="{":
                    l.pop()
                else:
                    return False
        return l==[]
                

        return l==[]
