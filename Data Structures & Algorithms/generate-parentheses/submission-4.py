class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        answer = []
        def backtrack(open_count: int, close_count: int, current: List[str]):
            if open_count == n and close_count == n:
                answer.append("".join(current))
                return
            if open_count < n:
                current.append("(")
                backtrack(open_count+1, close_count, current)
                current.pop()

            if close_count < open_count:
                current.append(")")
                backtrack(open_count, close_count+1, current)
                current.pop()

            #for each (, either put another ( or put ). use stack
        backtrack(0, 0, [])
        return answer