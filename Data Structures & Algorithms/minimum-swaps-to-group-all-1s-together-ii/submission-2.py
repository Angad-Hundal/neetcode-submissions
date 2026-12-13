class Solution:
    def minSwaps(self, nums: List[int]) -> int:

        # return min
        
        ones = sum(nums)
        inside = sum(nums[:ones])
        best = inside


        for start in range(1, len(nums)):
            inside += nums[(start+ones-1)%len(nums)] - nums[start-1]
            best = max(best, inside)
        
        return ones-best

        

