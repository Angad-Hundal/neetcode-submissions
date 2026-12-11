class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []
        parts = []
        

        # if [left; right] is palindrome then add it in parts
        # and do a dfs starting from right+1
        # and then pop the resul
        # and do dfs on left to right+1 (backtracking)
        def valid(left, right):

            while left<right:
                if s[left] != s[right]:
                    return False
                left = left + 1
                right = right - 1
            
            return True



        def dfs(left, right):

            if left == len(s):
                res.append(parts.copy())
                return
            

            if right >= len(s):
                return

            
            if valid(left, right):
                parts.append(s[left: right + 1])
                dfs(right+1, right+1)
                parts.pop()
            
            dfs(left, right+1)

        dfs(0,0)
        return res
         
