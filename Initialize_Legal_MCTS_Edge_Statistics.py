import numpy as np


def initialize_mcts_edges(policy_logits: np.ndarray, legal_mask: np.ndarray) -> dict:
    """
    Returns: N as an int64 array; W, Q, and P as float64 arrays in a dictionary.
    """
    x=np.asarray(policy_logits, dtype=np.float64).ravel()
    y=np.asarray(legal_mask, dtype=bool).ravel()
    if x.shape!=y.shape:
        raise ValueError("policy_logits and legal_mask must have the same shape.")
    z=x.shape[0]
    a=np.zeros(z, dtype=np.float64)
    if np.any(y):
        b=x[y]
        c=np.exp(b-np.max(b))
        a[y]=c/np.sum(c)
    return {"N":np.zeros(z,dtype=np.int64),"W":np.zeros(z,dtype=np.float64),
        "Q":np.zeros(z,dtype=np.float64),"P":a,}