class Solution:
    def minSwaps(self, nums: List[int]) -> int:

        # num of ones
        k = sum(nums) 
        inside = sum(nums[:k])

        best = inside

        for start in range(1, len(nums)):
            # inside += entering_elements - leaving_elements
            # % len(nums) because of circular 
            # let us say we have array of len 5
            # it will help us access 6th and 7th element too that is 0 and 1
            inside += nums[(start + k - 1) % len(nums)] - nums[start - 1]
            best = max(best, inside)

        return k - best
