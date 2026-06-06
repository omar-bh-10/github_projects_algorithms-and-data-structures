"""Classic dynamic-programming solutions with complexity notes."""
from __future__ import annotations


def fibonacci(n: int) -> int:
    """n-th Fibonacci number, bottom-up. Time O(n), space O(1)."""
    if n < 2:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def longest_common_subsequence(a: str, b: str) -> int:
    """Length of the LCS of two strings. Time/space O(len(a)*len(b))."""
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """0/1 knapsack max value. Time O(n*capacity), space O(capacity)."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def coin_change(coins: list[int], amount: int) -> int:
    """Fewest coins to make ``amount`` (-1 if impossible). Time O(amount*len)."""
    INF = amount + 1
    dp = [0] + [INF] * amount
    for c in range(1, amount + 1):
        for coin in coins:
            if coin <= c:
                dp[c] = min(dp[c], dp[c - coin] + 1)
    return dp[amount] if dp[amount] != INF else -1


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance. Time/space O(len(a)*len(b))."""
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return dp[m][n]
