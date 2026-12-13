class Solution:
    def longestPalindrome(self, s: str) -> str:

        if not s:
            return ""
        
        if len(s) == 1:
            return s
        

        def valid(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
            
        
        res = ""
        max_len = 0

        for left in range(0, len(s)):
            for right in range(left, len(s)):
                if (right - left + 1) > max_len and valid(left, right):
                    res = s[left:right + 1]
                    max_len = right - left + 1
        
        return res
        