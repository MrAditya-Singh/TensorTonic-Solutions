def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    
    """Returns [precision, recall] as a list of two floats."""
    
    top_k = set(recommended[:k])
    relevent = set(relevant)

    precison = len(top_k.intersection(relevant)) / k
    recall = len(top_k.intersection(relevant))  / len(relevant)

    return [precison, recall]