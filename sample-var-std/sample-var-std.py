import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x)
    mean = x.mean()
    b = 0.0
    for ch in x:
        b += (ch - mean)**2
    b = b/(len(x)-1)
    s = b**(1/2)
    return {"variance":b,"standard_deviation":s}