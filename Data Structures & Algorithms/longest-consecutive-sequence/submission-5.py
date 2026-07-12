class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        
        numSet = set(nums)
       
        for num in nums:
            if (num-1) not in numSet:
                ctr = 0
                while (num+ctr) in numSet:
                    ctr+=1
                res = max(res, ctr)
        return res


