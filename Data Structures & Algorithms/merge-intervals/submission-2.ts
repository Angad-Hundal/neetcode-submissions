class Solution {
    /**
     * @param {number[][]} intervals
     * @return {number[][]}
     */
    merge(intervals: number[][]): number[][] {
        let result: number[][] = []

        intervals.sort((a,b) => a[0] - b[0]);

        result.push(intervals[0])

        for (const [start, end] of intervals){

            let last_end = result[result.length - 1][1]

            if (start <= last_end){
                result[result.length - 1][1] = Math.max(end, last_end)
            } else {
                result.push([start, end])
            }
        }   

        return result
    }
}
