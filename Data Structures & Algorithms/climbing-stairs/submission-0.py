class Solution:
    def climbStairs(self, n: int) -> int:
        count = 0

        def helper(step):
            nonlocal count

            if step == n:
                count += 1
                return
            
            if step > n:
                return

            helper(step+1)
            helper(step+2)
        
        
        helper(0)
        return count