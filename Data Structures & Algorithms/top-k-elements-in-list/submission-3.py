class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        n = len(nums)
        freq = defaultdict(int) #num->count
        freq_count = [[] for i in range(n+1)]

        for i in range(n):
            freq[nums[i]]+=1
        
        for num, c in freq.items():
            freq_count[c].append(num)
        
        flat = [num for subls in freq_count for num in subls]
        n2 = len(flat)
        for i in range(k):
            res.append(flat[n2-i-1])
        return res

        


       
            