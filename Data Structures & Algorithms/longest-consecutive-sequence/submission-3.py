class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:   
        longest = 0
        nums_set = set(nums)
        for n in nums_set:
            if (n - 1) not in nums_set:
                curr = 1
                while (n + curr) in nums_set:
                    curr += 1
                longest = max(longest, curr)
        return longest