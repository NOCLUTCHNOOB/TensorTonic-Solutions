from math import sqrt

def euclidean_distance(x, y):
    s = 0.0
    for a, b in zip(x, y):
        d = a - b
        s += d * d
    return sqrt(s)