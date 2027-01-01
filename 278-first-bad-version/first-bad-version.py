# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l = 1
        e = n
        while l < e:
            mid = (l + e) // 2
            if isBadVersion(mid):
                e = mid
            else:
                l = mid + 1

        return l