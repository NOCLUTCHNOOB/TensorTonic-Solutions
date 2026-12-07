def poly(coeffs, x):
    result = 0.0
    for c in reversed(coeffs):
        result = result * x + c
    return result

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    fx = poly(coefficients, x)
    fxh = poly(coefficients, x + h)
    return (fx, fxh, (fxh - fx) / h)