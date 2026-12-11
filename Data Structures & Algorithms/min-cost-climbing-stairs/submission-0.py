class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        n = len(cost)
        
        if n == 0:
            return cost[0]
        elif n==1:
            return min(cost[0])
        
        dp = [-1]*(n+1)

        for idx in range(2, n+1):
            dp[idx] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
        
        return dp[n]

        

        