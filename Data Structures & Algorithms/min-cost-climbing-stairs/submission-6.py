from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        @cache
        def MS(i): # min cost to end on floor i
            if i<=1:
                return 0
            return min(MS(i-1) + cost[i-1], MS(i-2) + cost[i-2])
        return MS(len(cost))
