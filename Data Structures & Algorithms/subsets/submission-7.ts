class Solution {
    /**
     * @param {number[]} nums
     * @return {number[][]}
     */
    subsets(nums: number[]): number[][] {

        let result: number[][] = []
        let subset: number[] = []


        function helper(i: number){
            
            if (i >= nums.length){
                result.push([...subset])
                return
            }

            helper(i+1) // without the i

            // with the i
            subset.push(nums[i])
            helper(i+1)
            subset.pop()

        }

        helper(0)
        return result
    }
}
