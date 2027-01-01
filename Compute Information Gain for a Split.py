import numpy as np

def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    # Write code here
    y = np.asarray(y)
    split_mask = np.asarray(split_mask)
    def entropy(x):
        counts = np.bincount(x)
        probabilities = counts / len(x)
        return -np.sum(probabilities * np.log2(probabilities + 1e-9))  # Add a small value to avoid log(0)
    def split_entropy(labels, mask):
        ll= labels[mask]
        rl = labels[~mask]
        le = entropy(ll)
        re = entropy(rl)
        total_entropy=(len(ll) / len(labels)) * le + (len(rl) / len(labels)) * re
        return total_entropy
    original_entropy = entropy(y)
    split_entropy_value = split_entropy(y, split_mask)
    information_gain_value = original_entropy - split_entropy_value
    return information_gain_value

    # pass
    