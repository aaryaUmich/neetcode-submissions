class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diffMap = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            
            if nums[i] in diffMap:
                return [diffMap[nums[i]], i]
            else:
                diffMap[diff] = i