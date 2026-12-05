def mean_median_mode(x: list) -> dict:
    n = len(x)

    mean = sum(x) / n

    s = sorted(x)
    median = s[n // 2] if n & 1 else (s[n // 2 - 1] + s[n // 2]) / 2

    freq = {}
    mode = x[0]
    max_count = 0

    for v in x:
        c = freq.get(v, 0) + 1
        freq[v] = c
        if c > max_count:
            max_count = c
            mode = v

    return {"mean": mean, "median": median, "mode": mode}