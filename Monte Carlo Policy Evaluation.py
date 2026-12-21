import numpy as np

def mc_policy_evaluation(episodes: list, gamma: float, n_states: int) -> np.ndarray:
    """
    Returns the state values as a NumPy array.
    """
    # Write code here
    x=[[] for _ in range(n_states)]
    for i in episodes:
        y=0.0
        st=set()
        z=[0.0]*len(i)
        for j in range(len(i)-1,-1,-1):
            a,b=i[j]
            y=b+gamma*y
            z[j]=y
        for j,(a,b) in enumerate(i):
            if a not in st:
                x[a].append(z[j])
                st.add(a)
    y=np.zeros(n_states)
    for i in range(n_states):
        if len(x[i])>0:
            y[i]=np.mean(x[i])
    return y
    # pass