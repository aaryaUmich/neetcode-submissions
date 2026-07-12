import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        for i in range(len(nums)):
            if nums[i] == 0:
                res.append(int(math.prod(nums[0:i]))*int(math.prod(nums[i+1:len(nums)])))
            else:
                res.append(int(math.prod(nums)/nums[i]))
        return res
