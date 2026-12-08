class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        x, y = cost[n-2], cost[n-1]
        for i in range(n-3, -1, -1):
            tmp = cost[i] + min(x,y)
            y = x
            x = tmp
        return min(x,y)