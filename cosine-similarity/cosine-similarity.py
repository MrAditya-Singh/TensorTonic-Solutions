import math

def cosine_similarity(a, b):
    denom = math.hypot(*a) * math.hypot(*b)
    return sum(x * y for x, y in zip(a, b))/denom if denom else 0.0
