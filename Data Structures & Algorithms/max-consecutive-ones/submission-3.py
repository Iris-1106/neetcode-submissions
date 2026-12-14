class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cs=0
        ms=0
        for i in range(len(nums)):
            if nums[i]==1:
                cs=cs+1
                ms=max(cs,ms)
            else:
                cs=0
        return ms
            

        