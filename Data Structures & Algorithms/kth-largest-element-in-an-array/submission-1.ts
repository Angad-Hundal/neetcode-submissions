class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number}
     */
    findKthLargest(nums: number[], k: number): number {

        if (k < 1 || k > nums.length){
            return -1
        }

        nums.sort((a,b) => b-a)
        return nums[k-1]
        
    }
}
