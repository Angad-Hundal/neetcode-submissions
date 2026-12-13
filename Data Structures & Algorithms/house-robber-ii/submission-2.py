class Solution:
    def rob(self, nums: List[int]) -> int:

        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        def linear(nums):
            if not nums:
                return 0
            
            if len(nums) == 1:
                return nums[0]

            dp = [0] * len(nums)
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])

            for i in range(2, len(nums)):
                # include
                include = dp[i-2] + nums[i] 
                # skip
                skip = dp[i-1]
                dp[i] = max(include, skip)
            
            return dp[-1]

        include_first = linear(nums[:len(nums) - 1])
        skip_first = linear(nums[1:])
        
        return max(include_first, skip_first)
        