import csv
import itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "results"
LIMIT = 8.0
DELAYS = [0, 1, 2]


def load_travel_times():
    """Return Table 1 as a nested list, times[i][j] = minutes from zone i+1 to zone j+1."""
    with open(ROOT / "problem" / "travel_times.csv") as f:
        rows = list(csv.reader(f))[1:]
    return [[float(x) for x in r[1:]] for r in rows]


def load_population():
    """Return Table 2 as a list, population[j] = residents of zone j+1."""
    with open(ROOT / "problem" / "population.csv") as f:
        return [int(r["population"]) for r in csv.DictReader(f)]


def travel(times, station, zone, direction):
    """Minutes for an ambulance posted at station to reach zone, for one reading of Table 1."""
    return times[station][zone] if direction == "row" else times[zone][station]


def covered_zones(times, stations, direction, strict, delay):
    """Set of zones reached within the limit from at least one station."""
    zones = set()
    for z in range(len(times)):
        for s in stations:
            t = travel(times, s, z, direction) + delay
            if t < LIMIT or (not strict and t == LIMIT):
                zones.add(z)
    return zones


def mean_time(times, pop, stations, direction, delay):
    """Population-weighted mean minutes from the nearest station to each zone."""
    total = sum(pop)
    return sum(pop[z] * (min(travel(times, s, z, direction) for s in stations) + delay)
               for z in range(len(times))) / total


def best_placements(times, pop, k, direction, strict, delay):
    """All k-station sets reaching the most people, and that number."""
    best, winners = -1, []
    for stations in itertools.combinations(range(len(times)), k):
        n = sum(pop[z] for z in covered_zones(times, stations, direction, strict, delay))
        if n > best:
            best, winners = n, [stations]
        elif n == best:
            winners.append(stations)
    return best, winners


def label(zones):
    """Zone indices as a 1-based string such as '2 5'."""
    return " ".join(str(z + 1) for z in sorted(zones))


def write_csv(name, header, rows):
    """Write rows to results/<name> with a header row."""
    OUT.mkdir(exist_ok=True)
    with open(OUT / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    """Compute coverage tables and optimal placements for every case and write them as CSV."""
    times, pop = load_travel_times(), load_population()
    total = sum(pop)

    rows = []
    for direction in ["row", "column"]:
        for s in range(len(times)):
            zones = covered_zones(times, [s], direction, False, 0)
            rows.append([direction, s + 1, label(zones), sum(pop[z] for z in zones)])
    write_csv("single_station_coverage.csv",
              ["direction", "station_zone", "zones_covered", "population_covered"], rows)

    rows = []
    for direction in ["row", "column"]:
        for strict in [False, True]:
            for delay in DELAYS:
                for k in [3, 2, 1]:
                    best, winners = best_placements(times, pop, k, direction, strict, delay)
                    winners.sort(key=lambda st: mean_time(times, pop, st, direction, delay))
                    for rank, stations in enumerate(winners):
                        zones = covered_zones(times, stations, direction, strict, delay)
                        mt = mean_time(times, pop, stations, direction, delay)
                        rows.append([direction, "<" if strict else "<=", delay, k,
                                     label(stations), label(zones), best, total - best,
                                     round(mt, 3), rank == 0])
    write_csv("optimal_placements.csv",
              ["direction", "threshold", "added_delay_min", "ambulances", "station_zones",
               "zones_covered", "population_covered", "population_uncovered",
               "mean_response_time_min", "chosen"], rows)


if __name__ == "__main__":
    main()
