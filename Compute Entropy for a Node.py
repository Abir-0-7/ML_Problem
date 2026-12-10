import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    x=np.array(y)
    _, y=np.unique(x,return_counts=True)
    z=y/len(x)
    a=-np.sum(z* np.log2(z))
    # pass
    return float(a)