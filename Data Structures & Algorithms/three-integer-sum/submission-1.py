class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        
        for i, val in enumerate(nums):
            if i > 0 and val == nums[i-1]:
                continue
            l = i +1
            r = len(nums) -1
            while l < r:
                comp = nums[l] + nums[r]
                target = (val + comp)
                if target == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    while l < r and nums[l] == nums[l+1]:
                        l+=1
                    while l < r and nums[r] == nums[r-1]:
                        r-=1 
                    l+=1
                    r-=1
                elif target > 0:
                    r-=1
                else:
                    l+=1
        return res


