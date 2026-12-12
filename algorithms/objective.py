import numpy as np
from railway.constraints import evaluate_schedule

LOWER, UPPER = -10.0, 40.0

def fitness(candidate):
    return evaluate_schedule(np.clip(candidate, LOWER, UPPER))["cost"]
