class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # judge has n-1 incoming edges and no outgoing edges
        delta = defaultdict(int)

        for edge in trust:
            src = edge[0]
            dest = edge[1]
            delta[src] -=1
            delta[dest] +=1
        
        for i in range(1, n+1):
            if delta[i] == n-1:
                return i
        
        return -1
