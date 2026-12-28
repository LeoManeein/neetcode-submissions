class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        s = s.lower()
        while l < r:
            while l < r and not s[r:r+1].isalnum():
                r -= 1
            while l < r and not s[l:l+1].isalnum():
                l += 1
            if s[r] != s[l]:
                return False
            r -= 1
            l += 1
        return True
