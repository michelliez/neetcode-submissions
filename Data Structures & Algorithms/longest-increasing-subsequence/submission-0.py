from functools import cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #let lengthOfLIS be the length of the lis ending on index i
        #recurse:
            #if index at i > index at i-1, add 1 to previous
            #else keep value at previous
        @cache
        def LIS(i):
            best = 1
     
            for j in range(i):
                if nums[i] > nums[j]:
                    best = max(best, LIS(j) + 1)
            return best 
        return max(LIS(i) for i in range(len(nums)))