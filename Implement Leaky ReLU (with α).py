import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    a=np.array(x)
    """ solution 1
    
    b=[]
    for i in a:
        if i>=0:
            b.append(i)
        else:
            b.append(i*alpha)

    return np.array(b)
    """
    """solution 2"""
    # return np.where(a>=0,a,alpha*a)
    return np.maximum(a,a*alpha)
    # pass