import numpy as np
from .network import STATION_NAMES, DEFAULT_HEADWAY
from .timetable import DEFAULT_TRAINS

def evaluate_schedule(shifts, headway=DEFAULT_HEADWAY):
    shifts = np.asarray(shifts, dtype=float)
    departures = np.array([t["departure"] for t in DEFAULT_TRAINS]) + shifts
    order = np.argsort(departures)
    conflicts = 0
    waiting = 0.0
    for a, b in zip(order[:-1], order[1:]):
        gap = departures[b] - departures[a]
        if gap < headway:
            conflicts += 1
            waiting += headway - gap
    delay = float(np.maximum(shifts, 0).sum())
    completion = float((departures + 125).max())
    cost = delay + 0.5 * waiting + 10 * conflicts + 0.2 * completion
    return {"cost": cost, "delay": delay, "waiting": waiting,
            "conflicts": conflicts, "completion": completion}

def validate_timetable(shifts, headway=DEFAULT_HEADWAY):
    metrics = evaluate_schedule(shifts, headway)
    return {"valid": metrics["conflicts"] == 0, **metrics}
