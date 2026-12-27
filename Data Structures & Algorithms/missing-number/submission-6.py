class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        cur = len(nums) #n
        for i, num in enumerate(nums):
            cur ^= i^num 
            
        return cur
        