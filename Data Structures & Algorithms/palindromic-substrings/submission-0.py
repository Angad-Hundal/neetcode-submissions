class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def isValid(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        
        for left in range(len(s)):
            for right in range(left, len(s)):
                if isValid(left, right):
                    count += 1
        
        return count