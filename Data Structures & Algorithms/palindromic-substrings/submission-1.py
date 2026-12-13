class Solution:
    def countSubstrings(self, s: str) -> int:

        if not s:
            return 0

        dp = [[False]*len(s) for _ in range(len(s))]

        count = 0

        for left in range(len(s)-1, -1, -1):
            for right in range(left, len(s)):
                if (s[left] == s[right]) and ( right - left <=2 or  dp[left+1][right-1]):
                    dp[left][right] = True
                    count += 1
        
        return count



        