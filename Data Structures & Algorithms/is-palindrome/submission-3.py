class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        left = 0
        right = len(s) - 1
        ans = True
        while left < right:
            while not s[left].isalnum() and left < right:
                left += 1
            while not s[right].isalnum() and right > 0:
                right -= 1
            if left >= right:
                return ans
            if s[left] == s[right]:
                left += 1
                right -= 1
                ans = True
            else:
                return False
        return ans
