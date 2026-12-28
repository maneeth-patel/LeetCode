class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = {}
        i = 0
        mx = 0
        for j in range(len(s)):
            if s[j] in d:
                d[s[j]]+=1
            else:
                d[s[j]]=1
            while d[s[j]]>1:
                d[s[i]]-=1
                i+=1
            mx=max(mx, j-i+1)
        return mx
        