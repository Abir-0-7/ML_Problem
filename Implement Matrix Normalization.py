import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    m=np.array(matrix,dtype=float)
    if norm_type=="l1":
        norm=np.sum(np.abs(m),axis=axis,keepdims=True)
    elif norm_type=="l2":
        norm=np.sqrt(np.sum(m**2,axis=axis,keepdims=True))
    elif norm_type=="max":
        norm=np.max(np.abs(m),axis=axis,keepdims=True)
    else:
        raise ValueError("Invalid.")
    norm=np.where(norm==0,1,norm)
    return m/norm
    # pass
    