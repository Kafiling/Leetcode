class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {}
        def climbHelper(n:int) -> int:
            if n <= 1:
                return 1
            if n in dp:
                return dp.get(n)

            ways = climbHelper(n-1) + climbHelper(n-2)
            dp[n] = ways
            return ways

        
        return climbHelper(n)
        