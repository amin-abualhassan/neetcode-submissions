class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_of_nums = set()
        set_of_nums.update(nums)
        if len(set_of_nums) == len(nums):
            return False
        else:
            return True

        