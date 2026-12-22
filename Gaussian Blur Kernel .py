import math

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    # Write code here
    v=[]
    cn=size//2
    cnt=0
    for i in range(size):
        r=[]
        for j in range(size):
            x=i-cn
            y=j-cn
            ct=math.exp(-(x**2+y**2)/(2*sigma**2))
            r.append(ct)
            cnt+=ct
        v.append(r)
    for i in range(size):
        for j in range(size):
            v[i][j]/=cnt
    return v
    # pass