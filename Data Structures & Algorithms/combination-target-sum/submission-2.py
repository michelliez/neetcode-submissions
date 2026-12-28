class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
    #recurse for each element in array
        answer = []
        def backtrack(i: int, cur_path: List[int], remaining: int):
            if remaining == 0:
                answer.append(cur_path.copy())
                return
            if remaining < 0 or i>=len(nums):
                return

            #include nums[i], stay at index i
            cur_path.append(nums[i])
            backtrack(i, cur_path, remaining-nums[i])
            cur_path.pop()

            #skip nums[i], go to index i+1
            backtrack(i+1, cur_path, remaining)
        backtrack(0, [], target)
        return answer