class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        answer = []
        def backtrack(cur_perm: List[int]):
            if len(cur_perm) == len(nums):
                answer.append(cur_perm.copy())
                return 
            
            for num in nums:
                if num in cur_perm:
                    continue
                cur_perm.append(num)
                backtrack(cur_perm)
                cur_perm.pop()
        backtrack([])
        return answer
        