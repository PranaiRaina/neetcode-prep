class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
     l = 1
     r = len(numbers) 

     while l < r:
        val = numbers[l-1] + numbers[r-1]
        if val == target:
            return [l, r]
        elif val > target:
            r -= 1
        else:
            l +=1
    #l == r or >r