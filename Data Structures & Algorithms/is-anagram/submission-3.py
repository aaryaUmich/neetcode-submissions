class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashSet = {}

        for c in s:
            if c not in hashSet:
                hashSet[c]=1
            else:
                hashSet[c]+=1
        
        for c in t:
            if c not in hashSet:
                return False
            else:
                hashSet[c]-=1
        
        for val in hashSet:
            if hashSet[val]!=0:
                return False
        return True