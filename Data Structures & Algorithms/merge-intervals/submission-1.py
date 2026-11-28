
class Solution:
    """
    make a result array
    append the first entry in it
    iterate over the arrays in intervals
    if the start of the new array fall in the middle of the last one in putput
    update the end of output
    else append start,end 
    """
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        output = [intervals[0]]

        for start, end in intervals:
            lastEnd = output[-1][1]

            if start <= lastEnd:
                output[-1][1] = max(end, lastEnd)
            else:
                output.append([start, end])

        return output
