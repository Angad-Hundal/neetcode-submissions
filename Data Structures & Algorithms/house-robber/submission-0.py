class Solution:
    def rob(self, nums: List[int]) -> int:

        even = 0
        odd = 0
        
        
        for idx, num in enumerate(nums):
            if idx % 2 == 0:
                even += num
            else:
                odd += num
        
        return max(even, odd)
        

