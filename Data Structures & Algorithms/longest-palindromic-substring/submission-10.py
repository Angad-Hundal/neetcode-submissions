
class Solution:
    def longestPalindrome(self, s: str) -> str:

        resIdx, resLen = 0, 0
        n = len(s)

        dp = [[False] * n for _ in range(n)]


        for left in range(n):
            for right in range(left, len(n)):
                
                if s[left] == s[right] and (
                    right - left <= 2 or dp[left - 1][right - 1]
                ):
                    dp[left][right] = True

                    if resLen < (right - left + 1):
                        resIdx = left
                        resLen = right - left + 1

        return s[resIdx : resIdx + resLen]


    # def longestPalindrome(self, s: str) -> str:

    #     resIdx, resLen = 0, 0
    #     n = len(s)

    #     dp = [[False] * n for _ in range(n)]

    #     for left in range(n - 1, -1, -1):
    #         for right in range(left, n):

    #             if s[left] == s[right] and (
    #                 right - left <= 2 or dp[left + 1][right - 1]
    #             ):
    #                 dp[left][right] = True

    #                 if resLen < (right - left + 1):
    #                     resIdx = left
    #                     resLen = right - left + 1

    #     return s[resIdx : resIdx + resLen]

