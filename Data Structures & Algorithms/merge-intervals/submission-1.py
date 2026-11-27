class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda p: p[0])
        if len(intervals) == 0:
            return []
        res = [intervals[0]]
        
        for i in range(1, len(intervals)):
            s = intervals[i][0]
            e = intervals[i][1]
            if s <= res[-1][1]:
                res[-1][1] = max(e, res[-1][1])
            else:
                res.append([s, e])
        return res

# [[1, 4], [3, 4],  [5, 6]] -> [1, 4]