class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        s=sorted(set(nums),reverse=True)
        if len(s)>=3:
            return s[2]
        return s[0]

        