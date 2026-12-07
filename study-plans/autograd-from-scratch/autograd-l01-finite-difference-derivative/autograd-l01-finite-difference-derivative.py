def finite_difference_derivative(coefficients, x, h):
    xh = x + h
    fx = sum(c * x**i for i, c in enumerate(coefficients))
    fxh = sum(c * xh**i for i, c in enumerate(coefficients))
    return fx, fxh, (fxh - fx) / h