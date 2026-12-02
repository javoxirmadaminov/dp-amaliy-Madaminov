def tanga(coins, summa):
    INF = float("inf")
    dp = [INF] * (summa + 1)
    dp[0] = 0
    for x in range(1, summa + 1):
        for c in coins:
            if c <= x and dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
    return dp[summa]

print(tanga((1, 5, 6, 9), 11))  # 2
print(tanga((1, 3, 4), 6))      # 2