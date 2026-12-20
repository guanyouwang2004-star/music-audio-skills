import csv
import json
import math
import random
import statistics
import sys


def compare(rows, direction):
    sign = {"higher": 1, "lower": -1}[direction]
    tracks = {}
    for row in rows:
        name = row["track"].strip()
        delta = sign * (float(row["candidate"]) - float(row["baseline"]))
        if not name or name in tracks or not math.isfinite(delta):
            raise ValueError("Expected unique tracks and finite differences")
        tracks[name] = delta
    values = sorted(tracks.values())
    if not values:
        raise ValueError("No tracks")
    n = len(values)
    rng = random.Random(42)
    interval = None
    if n > 1:
        means = sorted(statistics.mean(rng.choices(values, k=n)) for _ in range(1000))
        interval = [means[24], means[974]]
    return {"tracks": n, "mean_improvement": statistics.mean(values), "bootstrap95": interval}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
        print(json.dumps(compare(csv.DictReader(stream), sys.argv[2])))
