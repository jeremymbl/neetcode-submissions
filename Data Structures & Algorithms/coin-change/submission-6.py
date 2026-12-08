class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf')]*(amount+1)

        dp[0] = 0

        for x in range(1, amount+1):
            mini = dp[x]
            for c in coins:
                if c <= x:
                    mini = min(mini, 1+dp[x-c])
            dp[x] = mini
        
        return dp[-1] if dp[-1] != float('inf') else -1
        