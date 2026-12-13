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

        # sting to bool
        dp = {}

        res = ""
        max_len = 0

        for left in range(0, len(s)):
            for right in range(left, len(s)):

                valid = False
                if s[left:right+1] in dp:
                    valid = dp[s[left:right+1]]
                else:
                    valid = valid(left, right)
                    dp[s[left:right+1]] = valid(left, right)

                
                if (right - left + 1) > max_len and valid:
                    res = s[left:right + 1]
                    max_len = right - left + 1
        
        return res
        