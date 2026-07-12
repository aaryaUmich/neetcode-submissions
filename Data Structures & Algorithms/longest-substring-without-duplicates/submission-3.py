class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0,0
        res = 0
        tracked = set()
        
        while r<len(s):
            while s[r] in tracked:
                tracked.remove(s[l])
                l+=1
            res = max(res, len(tracked)+1)
            tracked.add(s[r])
            r+=1
        
        return res
            

