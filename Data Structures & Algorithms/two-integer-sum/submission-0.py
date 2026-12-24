class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_set = set()
        for i in range(len(nums)):
            num = nums[i]
            if num in sum_set:
                return [nums.index(target - num), i]
            sum_set.add(target - num)
        return []