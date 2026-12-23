import math

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    """
    Returns a list of loss values.
    """
    L = []
    for i in range(len(y_pred)):
        p = min(1-eps,max(eps,y_pred[i]))
        L.append((-1)*(y_true[i]*math.log(p)+(1-y_true[i])*math.log(1-p)))
    return L