import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    v=np.sort(np.asarray(x,dtype=float))
    y=np.asarray(q,dtype=float)
    n=len(v)
    r=(y/100.0)*(n-1)
    l=np.floor(r).astype(int)
    u=np.ceil(r).astype(int)
    w=r-l

    return (1.0-w)*v[l]+w*v[u]
    # pass