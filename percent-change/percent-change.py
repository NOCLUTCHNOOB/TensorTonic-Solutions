def percent_change(series: list) -> list:
    """
    Returns the fractional change between consecutive values.
    """
    a = []
    n = len(series)
    for i in range(1,n):
        if series[i-1] == 0:
            a.append(0.0)
            continue
        a.append((series[i]-series[i-1])/series[i-1])
    return a