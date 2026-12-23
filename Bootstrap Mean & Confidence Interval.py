import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    x=np.asarray(x,dtype=float)
    n=np.random.default_rng(seed)
    m=x.size
    a=n.integers(0,m,size=(n_bootstrap,m))
    b=x[a].mean(axis=1)
    alpha=(1.0-ci)/2.0
    l,u=np.quantile(b,[alpha,1.0-alpha])
    return {
        "bootstrap_mean": float(b.mean()),
        "lower": float(l),
        "upper": float(u),
    }
    # pass