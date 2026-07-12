class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [int(0)]*len(nums)
        for i in range(0, len(nums)):
            if nums[i]!=0:
                res[i]= int(math.prod(nums)/nums[i])
            else:
                nums[i] = 1
                res[i] = int(math.prod(nums))
                nums[i] = 0
        
        return res

