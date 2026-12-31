import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    x=np.asarray(y_true,dtype=float)
    y=np.asarray(y_pred,dtype=float)
    z=np.abs(x-y)
    val=np.where(z<=delta,0.5*z**2,delta*z-.5*delta**2)
    return np.mean(val)
    # pass