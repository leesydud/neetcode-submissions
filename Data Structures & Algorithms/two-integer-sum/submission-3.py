class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_map = {}
        for i in range(len(nums)):
            num = nums[i]
            if (target - num) in sum_map.keys():
                return [sum_map.get(target - num), i]
            sum_map[num] = i
        return []