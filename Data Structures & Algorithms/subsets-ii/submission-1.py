class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        res = []
        sol = []

        def dfs(idx):
            if idx >= len(nums):
                res.append(sol.copy())
                return

            # Include nums[idx]
            sol.append(nums[idx])
            dfs(idx + 1)
            sol.pop()

            # Don't include nums[idx]
            while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                idx += 1

            dfs(idx + 1)

        dfs(0)
        return res


# class Solution:
# class Solution:
#     def subsets(self, nums: List[int]) -> List[List[int]]:

#         res = []
#         sol = []


#         def dfs(idx):
#             if idx >= len(nums):
#                 res.append(sol.copy())
#                 return 
            
#             # without idx 
#             dfs(idx+1)

#             # with idx
#             sol.append(nums[idx])
#             dfs(idx+1)
#             sol.pop()
        
#         dfs(0)
#         return res