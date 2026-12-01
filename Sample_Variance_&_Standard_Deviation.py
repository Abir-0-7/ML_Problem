import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    a=np.array(x)
    c=a-np.mean(a)
    d=a.size
    v=np.sum(c**2)/(d-1)
    sd=np.sqrt(v)
    return {"variance": v,"standard_deviation": sd}
    # pass