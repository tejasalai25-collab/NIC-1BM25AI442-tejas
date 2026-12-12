import numpy as np
from .objective import fitness, LOWER, UPPER

def firefly_algorithm(population=40, generations=100, alpha=0.25, beta0=1.0, gamma=0.01, seed=7, dimensions=5):
    rng = np.random.default_rng(seed)
    pop = rng.uniform(LOWER, UPPER, (population, dimensions))
    scores = np.array([fitness(x) for x in pop])
    history = []
    span = UPPER - LOWER
    for _ in range(generations):
        for i in range(population):
            for j in range(population):
                if scores[j] < scores[i]:
                    distance = np.linalg.norm(pop[i] - pop[j])
                    beta = beta0 * np.exp(-gamma * distance**2)
                    pop[i] += beta * (pop[j] - pop[i]) + alpha * (rng.random(dimensions)-0.5) * span
                    pop[i] = np.clip(pop[i], LOWER, UPPER)
                    scores[i] = fitness(pop[i])
        history.append(float(scores.min()))
    best = int(np.argmin(scores))
    return {"solution": pop[best].copy(), "cost": float(scores[best]), "history": history}
