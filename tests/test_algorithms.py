from algorithms.genetic import genetic_algorithm
from algorithms.firefly import firefly_algorithm

def test_algorithms_return_bounded_solution():
    for fn in (genetic_algorithm, firefly_algorithm):
        result = fn(population=12, generations=5, seed=2)
        assert len(result["solution"]) == 5
        assert all(-10 <= x <= 40 for x in result["solution"])
        assert result["cost"] >= 0
