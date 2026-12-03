def gradient_descent_quadratic(a: float, b: float, c: float,
                               x0: float, lr: float,
                               steps: int) -> float:
    r = 1 - 2 * a * lr

    if abs(r - 1.0) < 1e-12:
        return float(x0 - steps * lr * b)

    x_star = -b / (2 * a)
    return float(x_star + (x0 - x_star) * (r ** steps))