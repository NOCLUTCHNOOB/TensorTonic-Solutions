def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    e = a * b + c
    ih = 1.0 / h

    return (
        e,
        ((a + h) * b + c - e) * ih,
        (a * (b + h) + c - e) * ih,
        ((a * b + c + h) - e) * ih
    )