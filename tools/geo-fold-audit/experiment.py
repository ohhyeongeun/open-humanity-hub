"""Paired survey sites, two prediction domains and a synthetic 1-NN regression."""
# SPDX-License-Identifier: MIT OR Apache-2.0

from math import cos, dist, sin
from random import Random
from statistics import mean

from geo_fold_audit import audit


def run(seed):
    rng = Random(seed)
    sites = [(x * 1000, y * 1000) for x in range(6) for y in range(6)]
    points = [(x + dx, y) for x, y in sites for dx in (-10, 10)]
    random_fold = list(range(6)) * 12
    rng.shuffle(random_fold)
    splits = {"random": random_fold, "site": [i // 2 % 6 for i in range(len(points))]}
    rows = [f"{x},{y},{a},{b}" for (x, y), a, b in zip(points, *splits.values())]
    samples = ("x,y,random,site\n" + "\n".join(rows)).encode()
    a, b = rng.uniform(0, 6.28), rng.uniform(0, 6.28)

    def field(p):
        return sin(p[0] / 600 + a) + cos(p[1] / 600 + b)

    def error(p, train):
        neighbor = min(train, key=lambda q: dist(q, p))
        return abs(field(p) - field(neighbor))

    for domain, offset in [("local", 20), ("north", 950)]:
        targets = [(x, y + offset) for x, y in sites if domain == "local" or y == 5000]
        data = ("x,y\n" + "\n".join(f"{x},{y}" for x, y in targets)).encode()
        report = audit(samples, data, list(splits))
        truth = mean(error(p, points) for p in targets)
        for name, labels in splits.items():
            cv = mean(
                error(p, (q for q, g in zip(points, labels) if g != label))
                for p, label in zip(points, labels)
            )
            yield (domain, name), (report["splits"][name]["w1_m"], cv, truth, abs(cv - truth))


if __name__ == "__main__":
    results = {}
    for seed in range(50):
        for key, values in run(seed):
            results.setdefault(key, []).append(values)
    print("domain,split,W1_m,CV_MAE,target_MAE,absolute_MAE_gap")
    for key, rows in results.items():
        print(*key, *(f"{mean(v):.4f}" for v in zip(*rows)), sep=",")
