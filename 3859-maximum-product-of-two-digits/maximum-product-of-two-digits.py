class Solution:
    def maxProduct(self, n: int) -> int:
        m=float("-inf")
        n=list(map(int,str(n)))

        n.sort(reverse=True)
        return n[0]*n[1]
        # cp=0
        # c=0
        # m=float('-inf')

        # return n
        # for i in range(0,len(n)):
        #     cp*=int(n[i])
        #     c+=1
        #     if m<cp and c<=2:
        #         m=cp
        #     elif c>2:
        #         c=0
        #         cp=1
        # return m
        

