class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        c=0
        e=sorted(heights)
        for i in range(len(heights)):
            if heights[i]!=e[i]:
                c=c+1
        return c
        