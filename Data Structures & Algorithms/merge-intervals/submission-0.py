class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda p: p[0])
        res = []
        if len(intervals) == 0:
            return res
        
        for i in range(len(intervals)-1):
            s = intervals[i][0]
            e = intervals[i][1]
            next_s = intervals[i+1][0]
            next_e = intervals[i+1][1]
            if next_s <= e:
                if len(res) > 0 and next_s <= res[-1][1]:
                    res[-1][1] = max(next_e, res[-1][1])
                else:
                    res.append([s, max(e, next_e)])
            else:
                res.append([next_s, next_e])
        return res

# [[1, 4], [3, 4],  [4, 6]] -> [1, 4]