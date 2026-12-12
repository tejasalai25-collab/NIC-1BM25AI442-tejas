from dataclasses import dataclass

@dataclass(frozen=True)
class Station:
    name: str
    km: float

STATIONS = [
    Station("Karwar", 0), Station("Asnoti", 18), Station("Loliem", 37),
    Station("Canacona", 55), Station("Balli", 76), Station("Madgaon", 96),
]
STATION_NAMES = [s.name for s in STATIONS]
SEGMENT_MINUTES = [24, 25, 23, 27, 26]
DEFAULT_HEADWAY = 4
