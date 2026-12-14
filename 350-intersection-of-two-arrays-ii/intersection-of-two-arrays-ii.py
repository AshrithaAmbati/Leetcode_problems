class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l=[]
        for i in nums1:
            for j in nums2:
                if i==j:
                    l.append(i)
                    nums2.remove(i)
                    break
        return l 