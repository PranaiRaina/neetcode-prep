class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
     l = 1
     r = len(numbers) 

     for i in range(len(numbers)):
        for j in range(i+1, len(numbers)): #removes pairs already checked
            if numbers[i] + numbers[j] == target:
                return [i+1, j+1]


    #l == r or >r