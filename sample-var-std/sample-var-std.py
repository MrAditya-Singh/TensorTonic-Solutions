import math

def sample_var_std(x):
    n = len(x)
    m = sum(x) / n
    v = sum((v - m) ** 2 for v in x) / (n - 1)
    return {"variance": v, "standard_deviation": math.sqrt(v)}
