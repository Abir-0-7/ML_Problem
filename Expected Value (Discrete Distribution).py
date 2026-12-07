import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    a=0
    for i,j in zip(x,p):
        b=i*j
        a+=b
    return a