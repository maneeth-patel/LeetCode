class Solution:
    def minMoves(self, nums: list[int]) -> int:
        nums.sort()
        c=0
        for i in range(1,len(nums)):
            c+=nums[i]-nums[0]
        return c