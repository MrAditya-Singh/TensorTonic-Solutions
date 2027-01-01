import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    tot =0.0
    for outcome, probability in zip(x, p):
        tot += outcome * probability
    return tot