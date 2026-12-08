class Solution:
    def permute(self, nums):
        if not nums:
            return [[]]

        result = []

        for p in self.permute(nums[1:]):
            for i in range(len(p) + 1):
                result.append(p[:i] + [nums[0]] + p[i:])

        return result