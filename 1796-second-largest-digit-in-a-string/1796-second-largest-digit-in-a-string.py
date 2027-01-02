class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for i in s:
            if i.isdigit():
                l.append(int(i))
        t=set(l)
        if len(t) < 2:
            return -1
        return sorted(t)[-2]
        