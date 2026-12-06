def percent_change(series: list) -> list:
    out = []
    prev = series[0]

    for curr in series[1:]:
        out.append(0.0 if prev == 0 else (curr - prev) / prev)
        prev = curr

    return out