import numpy as np
from .objective import fitness, LOWER, UPPER

def genetic_algorithm(population=40, generations=100, mutation=0.12, seed=7, dimensions=5):
    rng = np.random.default_rng(seed)
    pop = rng.uniform(LOWER, UPPER, (population, dimensions))
    scores = np.array([fitness(x) for x in pop])
    history = []
    for _ in range(generations):
        ranked = np.argsort(scores)
        pop, scores = pop[ranked], scores[ranked]
        history.append(float(scores[0]))
        new = [pop[0].copy(), pop[1].copy()]
        while len(new) < population:
            ids = rng.integers(0, population, 4)
            p1 = pop[ids[:2][np.argmin(scores[ids[:2]])]]
            p2 = pop[ids[2:][np.argmin(scores[ids[2:]])]]
            cut = rng.integers(1, dimensions)
            child = np.concatenate([p1[:cut], p2[cut:]]).copy()
            mask = rng.random(dimensions) < mutation
            child[mask] += rng.normal(0, 5, mask.sum())
            new.append(np.clip(child, LOWER, UPPER))
        pop = np.asarray(new)
        scores = np.array([fitness(x) for x in pop])
    best = int(np.argmin(scores))
    return {"solution": pop[best], "cost": float(scores[best]), "history": history}
