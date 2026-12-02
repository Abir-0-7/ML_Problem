import numpy as np

def rmsprop_step(
    w: list,
    g: list,
    s: list,
    lr: float = 0.001,
    beta: float = 0.9,
    eps: float = 1e-8,
) -> tuple[list, list]:
    """
    Returns (new_w, new_s) with the same shapes as the inputs.
    """
    # Write code 
    x=np.asarray(w,dtype=np.float64)
    y=np.asarray(g,dtype=np.float64)
    z=np.asarray(s,dtype=np.float64)
    a=beta*z+(1.0-beta)*(y**2)
    b=x-(lr/np.sqrt(a+eps))*y
    return b.tolist(),a.tolist()
    