import numpy as np
from collections import Counter
def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    # Write code here
    cnt=Counter(y_train)
    mx=max(cnt,key=cnt.get)
    return np.full(len(X_test),mx,dtype=int)
    # pass
    