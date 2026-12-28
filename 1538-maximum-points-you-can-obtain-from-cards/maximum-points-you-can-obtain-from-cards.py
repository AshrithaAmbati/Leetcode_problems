class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        res=sum(cardPoints[:k])
        total=res
        for i in range(k):
            total-=cardPoints[k-1-i]
            total+=cardPoints[len(cardPoints)-1-i]
            
            res=max(res,total)
        return res