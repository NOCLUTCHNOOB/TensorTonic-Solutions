def sample_var_std(x: list) -> dict:
    n = len(x)
    m = sum(x) / n

    ss = 0.0
    for v in x:
        t = v - m
        ss += t * t

    var = ss / (n - 1)
    return {"variance": var, "standard_deviation": var ** 0.5}