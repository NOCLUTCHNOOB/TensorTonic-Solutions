def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    e = d(a,b,c)
    return (e,(d(a+h,b,c)-e)/h,(d(a,b+h,c)-e)/h,(d(a,b,c+h)-e)/h)

def d(a,b,c):
    return a*b+c
