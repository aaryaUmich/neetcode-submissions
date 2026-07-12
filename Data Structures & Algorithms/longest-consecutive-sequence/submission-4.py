class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSorted = sorted(set(nums))

        counter = 0

        lens = []

        if len(numsSorted) == 0:
            return 0
        elif len(numsSorted)==1:
            return 1
        else:
            for i in range(1, len(numsSorted)):
                if numsSorted[i] == numsSorted[i-1]+1:
                    counter+=1
                    if i == len(numsSorted)-1:
                        lens.append(counter)
                else:
                    lens.append(counter)
                    counter = 0

            return max(lens)+1