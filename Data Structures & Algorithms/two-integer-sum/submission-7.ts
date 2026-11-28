class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums: number[], target: number): number[] {

        let mapping = new Map<number, number>();

        for (const [index, value] of nums.entries()){
            let diff = target - value;

            if (mapping.has(diff)){
                return [mapping.get(diff), index]
            } else {
                mapping.set(value, index)
            }
        }
    }
}
