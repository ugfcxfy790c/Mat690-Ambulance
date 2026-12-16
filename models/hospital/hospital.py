import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coverage"))
from coverage import LIMIT, load_population, load_travel_times

OUT = Path(__file__).resolve().parent / "results"


def to_hospital(times, zone, hospital, direction):
    """Minutes from zone to the hospital; 'row' reads Table 1 as row = origin (A1)."""
    return times[zone][hospital] if direction == "row" else times[hospital][zone]


def main():
    """Score every zone as the hospital site and write the results as CSV."""
    times, pop = load_travel_times(), load_population()
    total = sum(pop)
    rows = []
    for direction in ["row", "column"]:
        for h in range(len(times)):
            t = [to_hospital(times, z, h, direction) for z in range(len(times))]
            covered = sum(p for p, x in zip(pop, t) if x <= LIMIT)
            mean = sum(p * x for p, x in zip(pop, t)) / total
            rows.append([direction, h + 1, covered, total - covered, round(mean, 2), max(t)])
    OUT.mkdir(exist_ok=True)
    with open(OUT / "hospital_sites.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["direction", "hospital_zone", "population_within_8_min",
                    "population_beyond_8_min", "mean_time_min", "max_time_min"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
