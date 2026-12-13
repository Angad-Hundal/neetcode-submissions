
class Solution:
    def longestPalindrome(self, s: str) -> str:

        if not s:
            return ""

        n = len(s)
        dp = [[False] * n for _ in range(n)]

        res = ""
        max_len = 0

        for length in range(1, n + 1):
            for left in range(n - length + 1):

                right = left + length - 1

                if s[left] == s[right]:

                    if length <= 3:
                        dp[left][right] = True
                    else:
                        dp[left][right] = dp[left + 1][right - 1]

                if dp[left][right] and length > max_len:
                    res = s[left:right + 1]
                    max_len = length

        return res
