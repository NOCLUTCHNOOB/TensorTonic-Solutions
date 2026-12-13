import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    return (float)(sum((y_pred[i]-y_true[i])*(y_pred[i]-y_true[i]) for i in range(len(y_pred)))/len(y_pred))