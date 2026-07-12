class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pairingDict = defaultdict(list) #empty dict, default val list

        for s in strs:
            count = [0] * 26 #no freqs. pop. yet

            #populate count based on curr 
            for c in s:
                count[ord(c)-ord('a')]+=1
            
            pairingDict[tuple(count)].append(s)
        
        return pairingDict.values()


