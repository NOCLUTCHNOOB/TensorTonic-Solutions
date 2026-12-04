import numpy as np

def sample_var_std(x: list) -> dict:
    x = np.asarray(x)

    return {
        "variance": np.var(x, ddof=1),
        "standard_deviation": np.std(x, ddof=1)
    }