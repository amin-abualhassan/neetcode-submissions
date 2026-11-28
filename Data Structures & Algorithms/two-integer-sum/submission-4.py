class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        listOfTuples = []

        for i in range(len(nums)):
            listOfTuples.append(list((i, nums[i])))

        listOfTuples.sort(key=lambda tup: tup[1])

        left = 0
        right = len(listOfTuples)-1

        while left<right:
            if listOfTuples[right][1]+listOfTuples[left][1] < target:
                left += 1
            elif listOfTuples[right][1]+listOfTuples[left][1] > target:
                right -= 1
            else:
                return sorted(list((listOfTuples[left][0], listOfTuples[right][0])))
        
        return []
