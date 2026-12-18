class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        length = int(n/3)
        count = defaultdict(int)
        res = []
        for i in range(n):
            if count[nums[i]] >= length and nums[i] not in res:
                res.append(nums[i])
            count[nums[i]]+=1
        return res

            