def edit_distance(s1: str, s2: str) -> int:
    if len(s1) < len(s2):
        s1, s2 = s2, s1

    dp = list(range(len(s2) + 1))

    for i, a in enumerate(s1, 1):
        diagonal = i - 1
        dp[0] = i

        for j, b in enumerate(s2, 1):
            old = dp[j]

            dp[j] = min(
                dp[j] + 1,
                dp[j - 1] + 1,
                diagonal + (a != b)
            )

            diagonal = old

    return dp[-1]