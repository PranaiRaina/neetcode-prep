class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n2 = 2 * len(nums)
        n = len(nums)
        ans = []
        for i in range(n2):
            ans.append(nums[i % n])
        return ans