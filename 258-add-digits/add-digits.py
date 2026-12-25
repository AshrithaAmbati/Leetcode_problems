class Solution:
    def addDigits(self, num: int) -> int:
        t=num
        while num>=10:
            c=0
            while num>0:
                r=num%10
                c+=r
                num=num//10
            num=c
        return num


