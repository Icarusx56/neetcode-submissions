class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()
        for index,value in enumerate(nums):
            difference = target - value
            
            if difference in d:
                return [d[difference], index]
            d[value] = index    
        