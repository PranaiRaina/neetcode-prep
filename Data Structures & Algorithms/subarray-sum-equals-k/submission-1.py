class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int) #prefix sum -> counts
        prefix[0]+=1 
        count = 0
        agg = 0
        for i in range(len(nums)):
            agg += nums[i]
            prefix[agg]+=1
            comp = agg - k
            if comp in prefix: #agg - prev prefix = k 
                count+=prefix[comp]
        
        return count


