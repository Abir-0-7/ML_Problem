import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    x= np.asarray(param, dtype=np.float64)
    y= np.asarray(grad, dtype=np.float64)
    z= np.asarray(m, dtype=np.float64)
    vp= np.asarray(v, dtype=np.float64)
    m_new=beta1*z+(1.0-beta1)*y
    v_new=beta2*vp+(1.0-beta2)*(y**2)
    xt=m_new/(1.0-beta1**t)
    yt=v_new/(1.0-beta2**t)
    param_new=x-lr*xt/(np.sqrt(yt)+eps)
    return param_new,m_new,v_new