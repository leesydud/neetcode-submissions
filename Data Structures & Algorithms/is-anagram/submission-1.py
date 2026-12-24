class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars = {}
        for c in s:
            if c not in chars:
                chars[c] = 0
            chars[c] += 1
        for c in t:
            if c in chars:
                chars[c] -= 1
                if chars[c] == 0:
                    del chars[c]
            else:
                return False
        if len(chars) == 0:
            return True
        return False