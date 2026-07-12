class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        buckets = [[] for i in range(len(nums)+1)]
        res = []

        for num in nums:
            if num in freqMap:
                freqMap[num]+=1
            else:
                freqMap[num] = 1
        
        for val in freqMap:
            buckets[freqMap[val]].append(val)
        
        #iterate bkwd thru buckets k times

        for f in range(len(buckets) - 1, 0, -1):
            for num in buckets[f]:
                res.append(num)
            if len(res) == k:
                return res

            
        
        


