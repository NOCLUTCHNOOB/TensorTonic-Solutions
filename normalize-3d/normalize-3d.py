from math import sqrt
import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    if isinstance(v[0], (int, float)):
        x, y, z = v
        n = sqrt(x*x + y*y + z*z)

        if n == 0:
            return np.array([0.0, 0.0, 0.0])

        inv = 1.0 / n
        return np.array([x*inv, y*inv, z*inv])

    out = []

    for x, y, z in v:
        n = sqrt(x*x + y*y + z*z)

        if n == 0:
            out.append([0.0, 0.0, 0.0])
        else:
            inv = 1.0 / n
            out.append([x*inv, y*inv, z*inv])

    return np.array(out)
