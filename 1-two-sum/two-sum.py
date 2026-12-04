class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        for i in range(0,len(nums)):
            c=target-nums[i]
            if c in d:
                return [i,d[c]]
            d[nums[i]]=i

        