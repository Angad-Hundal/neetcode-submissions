class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                start = len(res) - len(new_subsets)
            else:
                start = 0

            new_subsets = []

            for j in range(start, len(res)):
                new_subsets.append(res[j] + [nums[i]])

            res += new_subsets

        return res