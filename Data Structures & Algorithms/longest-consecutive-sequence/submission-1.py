class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()
        longest = 1
        cur = 1
        for i in range(1, len(nums)):
            diff = nums[i] - nums[i - 1]
            if diff == 1:
                cur += 1
            elif diff != 0:
                longest = max(cur, longest)
                cur = 1
        longest = max(cur, longest)
        return longest