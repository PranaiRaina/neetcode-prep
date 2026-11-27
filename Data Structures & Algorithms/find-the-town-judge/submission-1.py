class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        #if key that doesnt have val  and every bi trusts that ai 
        trusted = defaultdict(list)
        res = -1
        for i in range(len(trust)):
            ai = trust[i][0]
            bi = trust[i][1]
            trusted[bi].append(ai) #everybody trusts the judge (len(trusted[bi]) == n-1 and no bi in any list)

        for i in range(1, n+1):
            if len(trusted[i]) == n-1:
                res = i
                for j in range(1, n+1):
                    if j == res:
                        continue
                    if res in trusted[j]:
                        return -1
        return res