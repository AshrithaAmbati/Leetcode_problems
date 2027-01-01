# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # for i in range(1,n+1):
        #     if isBadVersion(i):
        #         return i
        l = 1
        e = n
        while l < e:
            mid = (l + e) // 2
            if isBadVersion(mid):
                e = mid
            else:
                l = mid + 1

        return l