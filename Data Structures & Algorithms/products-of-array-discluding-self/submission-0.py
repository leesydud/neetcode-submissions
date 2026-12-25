class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        prefix = [0] * n
        suffix = [0] * n
        prefix_p = 1
        suffix_p = 1
        for i in range(n):
            prefix_p *= nums[i]
            prefix[i] = prefix_p
            suffix_p *= nums[n - i - 1]
            suffix[n - i - 1] = suffix_p
        res[0] = suffix[1]
        res[n - 1] = prefix[n - 2]
        for i in range(1, n - 1):
            res[i] = prefix[i - 1] * suffix[i + 1]
        return res