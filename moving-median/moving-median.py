def moving_median(values: list, window_size: int) -> list:
    """
    Returns the median of every complete sliding window.
    """
    mean = []
    if window_size%2==0:
        x = window_size//2
        for i in range(len(values)-window_size+1):
            y = sorted(values[i:i+window_size])
            mean.append((y[x]+y[x-1])/2)
        return mean
    else:
        x = window_size//2
        for i in range(len(values)-window_size+1):
            y = sorted(values[i:i+window_size])
            mean.append(y[x])
        return mean
    return mean