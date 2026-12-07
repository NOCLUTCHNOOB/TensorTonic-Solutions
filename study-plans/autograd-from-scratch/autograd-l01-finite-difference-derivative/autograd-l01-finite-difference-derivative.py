import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    fxh = sum((coefficients[i]*(x+h)**i) for i in range(len(coefficients)))
    fx = sum((coefficients[i]*(x)**i) for i in range(len(coefficients)))
    return (fx,fxh,(fxh-fx)/h)