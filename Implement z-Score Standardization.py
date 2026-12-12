import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    x=np.asarray(X,dtype=float)
    y=np.mean(x,axis=axis,keepdims=True)
    z=np.std(x,axis=axis,ddof=0,keepdims=True)
    c=np.zeros_like(x,dtype=float)
    np.divide(x-y,z,out=c,where=z>eps)
    return c
    # pass
