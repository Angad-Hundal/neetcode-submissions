class Solution:
    def longestPalindrome(self, s: str) -> str:

        if not s:
            return ""
        
        n = len(s)

        resIdx = 0
        resLen = 0
        
        dp = [[False] * n for _ in range(n) ]

        for left in range(n-1, -1, -1):
            for right in range(left, n):
                if s[left] == s[right] and ( right-left <= 2 or dp[left+1][right-1]):
                    dp[left][right] = True

                    if (right-left+1) > resLen:
                        resLen = right - left + 1
                        resIdx = left
        
        return s[resIdx : resIdx+resLen]


        