class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freqMap = defaultdict(list)

        for word in strs:
            freqList = [0]*26
            for char in word:
                freqList[ord(char)-ord('a')]+=1
            
            freqMap[str(freqList)].append(word)

        return list(freqMap.values())



