class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        count = [[] for i in range(len(nums)+1)]

        for num in nums:
            res[num] += 1

        for num, freq in res.items():
            count[freq].append(num)
        
        ls = []
        for i in range(len(count)-1, 0, -1):
            for val in count[i]:
                ls.append(val)
                if len(ls) == k:
                    return ls
            