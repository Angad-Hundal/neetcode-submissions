class Solution:
    def rob(self, nums: List[int]) -> int:

        if not nums:
            return 0
        
        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            return max(nums[0], nums[1])
        

        dp = [0] * len(nums)

        for i in range(2, len(nums)):
            skip = dp[i-1]
            include = dp[i-2] + nums[i]

            dp[i] = max(skip, include)
        
        return dp[-1] + 1
        