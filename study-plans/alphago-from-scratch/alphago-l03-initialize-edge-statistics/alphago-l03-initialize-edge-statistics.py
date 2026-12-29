import numpy as np

def initialize_mcts_edges(policy_logits, legal_mask):
    """
    Returns: A dictionary containing aligned N, W, Q, and P arrays.
    """
    logits = np.asarray(policy_logits, dtype=np.float64)
    legal = np.asarray(legal_mask, dtype=bool)
    count = logits.size

    largest = -np.inf
    for action in range(count):
        if legal[action] and logits[action] > largest:
            largest = logits[action]

    priors = np.zeros(count, dtype=np.float64)
    total = np.float64(0.0)
    for action in range(count):
        if legal[action]:
            priors[action] = np.exp(logits[action] - largest)
            total += priors[action]

    for action in range(count):
        priors[action] /= total

    return {
        "N": np.zeros(count, dtype=np.int64),
        "W": np.zeros(count, dtype=np.float64),
        "Q": np.zeros(count, dtype=np.float64),
        "P": priors,
    }
