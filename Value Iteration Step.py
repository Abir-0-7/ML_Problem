def value_iteration_step(values: list, transitions: list, rewards: list, gamma: float) -> list[float]:
    """
    Returns one updated floating-point value for every state.
    """
    # Write code here
    x=[]
    for i in range(len(values)):
        y=float('-inf')
        for j in range(len(transitions[i])):
            z=0.0
            for a,b in enumerate(transitions[i][j]):
                z+=b*values[a]
            c=rewards[i][j]+gamma*z
            y=max(y,c)
        x.append(float(y))
    return x
    # pass
    