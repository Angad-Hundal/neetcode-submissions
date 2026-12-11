class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        twice = set()
        once = set()

        for num in nums:
            if num in once:
                once.remove(num)
                twice.add(num)
        
        for e in once:
            return e
            