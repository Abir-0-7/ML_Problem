import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf=[(1-p) if i==0 else p if i==1 else 0 for i in x]
    mean=p
    variance=p*(1-p)
    return {'pmf': pmf, 'mean': mean, 'variance': variance}
    # pass