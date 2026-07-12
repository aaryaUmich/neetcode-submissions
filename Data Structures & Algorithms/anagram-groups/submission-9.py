class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freqMap = defaultdict(list)
        freqList = [0]*26

        for word in strs:
            for char in word:
                freqList[ord(char)-ord('a')]+=1
            
            freqMap[str(freqList)].append(word)

            freqList = [0]*26

        return list(freqMap.values())



