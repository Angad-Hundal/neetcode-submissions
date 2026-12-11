class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = []
        parts = []


        def valid(left, right):
            while left<right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
    

        def backtrack(left):

            if left >= len(s):
                res.append(parts.copy())
                return
            
            for right in range(left, len(s)):
                if valid(left, right):
                    parts.append(s[left: right+1])
                    backtrack(right+1)
                    parts.pop()


        backtrack(0)
        return res