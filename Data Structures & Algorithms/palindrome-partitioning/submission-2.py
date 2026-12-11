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
    

        def backtrack(left, right):

            if left == len(s):
                res.append(parts.copy())
                return

            if right >= len(s):
                return
            
            if valid(left, right):
                # consider the right
                parts.append(s[left:right+1])
                backtrack(right+1, right+1)
                # pop the right considered 
                # so we explore other possibility too
                parts.pop()
            
            backtrack(left, right+1)


        backtrack(0,0)
        return res