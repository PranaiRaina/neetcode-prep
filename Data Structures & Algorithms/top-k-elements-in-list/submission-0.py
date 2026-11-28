class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        freq = [[] for i in range(len(nums)+1)]

        for num in nums:
            count[num] += 1
        for num, c in count.items():
            freq[c].append(num)
        
        result = []
        for i in range(len(freq)-1, 0, -1):
            for n in freq[i]:
                if n:
                    result.append(n)
        return result[:k]
