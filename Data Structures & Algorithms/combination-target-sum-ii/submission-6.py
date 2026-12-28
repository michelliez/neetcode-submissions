class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        answer = []
        def backtrack(i: int, cur_path: List[int], remaining: int):
            if remaining == 0:
                answer.append(cur_path.copy())
                return
            if remaining < 0 or i>=len(candidates):
                return

            #include candidates[i], stay at index i
            cur_path.append(candidates[i])
            backtrack(i+1, cur_path, remaining-candidates[i])
            cur_path.pop()

            #skip candidates[i] and all duplicates
            while i+1< len(candidates) and candidates[i]==candidates[i+1]:  
                i+=1
            backtrack(i+1, cur_path, remaining)
        backtrack(0, [], target)
        return answer