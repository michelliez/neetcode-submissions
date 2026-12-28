class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answer = []
        def backtrack(i: int, subset: List[int]):
            if i>=len(nums):
                answer.append(subset.copy())
                return
            subset.append(nums[i])
            backtrack(i+1, subset)
            subset.pop()

            while i<len(nums)-1 and nums[i] == nums [i+1]:
                i+= 1
            backtrack(i+1, subset)
            
        backtrack(0, [])
        return answer