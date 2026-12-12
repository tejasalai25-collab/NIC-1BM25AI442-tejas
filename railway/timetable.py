import pandas as pd
from .network import STATION_NAMES, SEGMENT_MINUTES

DEFAULT_TRAINS = [
    {"train": "Coastal Express", "priority": 1, "departure": 0, "dwell": 3},
    {"train": "Western Passenger", "priority": 2, "departure": 12, "dwell": 5},
    {"train": "Konkan Intercity", "priority": 1, "departure": 25, "dwell": 3},
    {"train": "Harbour Local", "priority": 3, "departure": 38, "dwell": 6},
    {"train": "Coastal Mail", "priority": 2, "departure": 52, "dwell": 4},
]

def build_timetable(shifts):
    rows = []
    for train, shift in zip(DEFAULT_TRAINS, shifts):
        t = float(train["departure"]) + float(shift)
        for i, station in enumerate(STATION_NAMES):
            rows.append({
                "Train": train["train"], "Priority": train["priority"],
                "Station": station, "Arrival (min)": round(t, 1),
                "Departure (min)": round(t + (train["dwell"] if i < len(STATION_NAMES)-1 else 0), 1),
            })
            if i < len(SEGMENT_MINUTES):
                t += SEGMENT_MINUTES[i] + train["dwell"]
    return pd.DataFrame(rows)
