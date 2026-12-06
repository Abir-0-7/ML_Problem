import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    if not seqs:
        return np.empty((0, 0), dtype=int)

    x=max_len if max_len is not None else max((len(seq) for seq in seqs), default=0)
    p=np.full((len(seqs),x),pad_value,dtype=int)

    if x>0:
        for i,j in enumerate(seqs):
            n=min(len(j),x)
            if n>0:
                p[i, :n]=j[:n]

    return p
    # pass
    