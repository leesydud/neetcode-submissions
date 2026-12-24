class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        ret = []
        for string in strs:
            sorted_str = "".join(sorted(string))
            if sorted_str not in anagrams:
                anagrams[sorted_str] = len(anagrams)
                ret.append([])
            ret[anagrams[sorted_str]].append(string)
        return ret