from bisect import bisect_left, insort

def moving_median(values: list, window_size: int) -> list:
    n = len(values)
    if window_size > n:
        return []

    window = sorted(values[:window_size])
    result = []

    mid = window_size // 2

    if window_size & 1:
        result.append(window[mid])
    else:
        result.append((window[mid - 1] + window[mid]) / 2)

    for i in range(window_size, n):
        old = values[i - window_size]
        window.pop(bisect_left(window, old))
        insort(window, values[i])

        if window_size & 1:
            result.append(window[mid])
        else:
            result.append((window[mid - 1] + window[mid]) / 2)

    return result