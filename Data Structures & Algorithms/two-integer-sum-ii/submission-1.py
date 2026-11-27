class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res = []
        for i in range(len(numbers)): 
            if (target - numbers[i]) in numbers:
                res.extend([i+1, numbers.index(target - numbers[i])+1])
                if len(res) == 2:
                    break
        return res