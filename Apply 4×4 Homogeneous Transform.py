import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # Write code here
    x=np.asarray(T,dtype=float)
    y=np.asarray(points,dtype=float)
    a=y.ndim==1
    b=np.concatenate([y.reshape(-1,3),np.ones((y.reshape(-1,3).shape[0],1))],axis=1)
    t=(x@b.T).T
    r=t[:,:3] if not a else t[0:,3]
    return r
    # pass
    