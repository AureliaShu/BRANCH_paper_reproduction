def compute_joint_probability(probabilities):
    joint = 1.0
    for p in probabilities.values():
        joint *= p
    return joint