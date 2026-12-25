class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = strs[0]
        for string in strs:
            while not string.startswith(res):
                res = res[0:-1]
        return res