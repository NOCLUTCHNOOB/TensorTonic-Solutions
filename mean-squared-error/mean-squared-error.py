def mean_squared_error(y_pred: list, y_true: list) -> float:
    s = 0.0
    n = len(y_pred)

    for a, b in zip(y_pred, y_true):
        d = a - b
        s += d * d

    return s / n