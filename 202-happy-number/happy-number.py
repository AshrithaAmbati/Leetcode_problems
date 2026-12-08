class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n not in seen:
            seen.add(n)

            i = n
            r = 0

            while i > 0:
                res = i % 10
                r += res * res
                i //= 10

            if r == 1:
                return True

            n = r

        return False
        # i=n
        # r=0
        # while(r>=0):
        #     while(i>0):
        #         res=i%10
        #         r+=(res)*res
        #         i=i//10
        # return r
