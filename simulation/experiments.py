import numpy as np
from algorithms.genetic import genetic_algorithm
from algorithms.firefly import firefly_algorithm
from railway.constraints import evaluate_schedule

def run_comparison(population=40, generations=100, seed=7):
    ga = genetic_algorithm(population, generations, seed=seed)
    fa = firefly_algorithm(population, generations, seed=seed)
    return {
        "Genetic Algorithm": {**ga, "metrics": evaluate_schedule(ga["solution"])},
        "Firefly Algorithm": {**fa, "metrics": evaluate_schedule(fa["solution"])},
    }

def repeated_experiments(runs=20, population=30, generations=60, seed=100):
    rows = []
    for i in range(runs):
        for name, fn in [("Genetic Algorithm", genetic_algorithm), ("Firefly Algorithm", firefly_algorithm)]:
            result = fn(population, generations, seed=seed+i)
            m = evaluate_schedule(result["solution"])
            rows.append({"Run": i+1, "Algorithm": name, **m})
    return rows
