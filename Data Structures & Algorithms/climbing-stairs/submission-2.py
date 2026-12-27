class Solution:
    def climbStairs(self, n: int) -> int:
        seen = {}
        def num_steps(i): #number of ways to end on step i
            if i==0:
                return 0
            if i==1:
                return 1
            if i == 2:
                return 2
            if (i-1) not in seen:
                seen[i-1] = num_steps(i-1)
            if (i-2) not in seen:
                seen[i-2] = num_steps(i-2)
            return seen[i-1] + seen[i-2]
            
        return num_steps(n)