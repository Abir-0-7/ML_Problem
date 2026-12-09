def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    x=recommended[:k]
    y=len(set(x) & set(relevant))
    a=y/k if k>0 else 0.0
    b=y/len(set(relevant)) if relevant else 0.0
    return [a,b]
    # pass
    
    