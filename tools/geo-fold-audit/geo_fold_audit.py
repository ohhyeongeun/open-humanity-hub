"""Audit geographic transfer distances in existing cross-validation splits."""
# SPDX-License-Identifier: MIT OR Apache-2.0

from __future__ import annotations

import argparse
import csv
import io
import itertools
import json
from bisect import bisect_right
from collections.abc import Sequence
from hashlib import sha256
from math import dist, fsum, isfinite
from pathlib import Path
from statistics import median
from typing import Any

VERSION = "0.1.0"
Point = tuple[float, float]


def read_points(
    data: bytes, columns: Sequence[str] = ()
) -> tuple[list[Point], dict[str, list[str]]]:
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    names = reader.fieldnames or []
    if len(set(names)) != len(names) or not {"x", "y", *columns} <= set(names):
        raise ValueError("check missing or repeated headers: x, y and requested folds")
    points: list[Point] = []
    groups: dict[str, list[str]] = {col: [] for col in columns}
    for row in reader:
        try:
            x_val = float(row["x"])
            y_val = float(row["y"])
            xy: Point = (x_val, y_val)
            if None in row or not all(isfinite(v) and abs(v) <= 1e12 for v in xy):
                raise ValueError
            for key, labels in groups.items():
                label = (row[key] or "").strip()
                if not label:
                    raise ValueError
                labels.append(label)
            points.append(xy)
        except (TypeError, ValueError):
            raise ValueError(
                f"invalid coordinate, fold or width on line {reader.line_num}"
            ) from None
    if not points:
        raise ValueError("empty point set")
    return points, groups


def mismatch(cv: Sequence[float], target: Sequence[float]) -> dict[str, float]:
    """Integrate the signed parts of the empirical CDF gap on its joint support."""
    a, b = sorted(cv), sorted(target)
    knots = sorted(set(a + b))
    near: list[float] = []
    far: list[float] = []
    for x, y in itertools.pairwise(knots):
        gap = bisect_right(a, x) / len(a) - bisect_right(b, x) / len(b)
        (near if gap >= 0 else far).append(abs(gap) * (y - x))
    return {
        "cv_nearer_m": fsum(near),
        "cv_farther_m": fsum(far),
        "w1_m": fsum(near) + fsum(far),
    }


def profile(values: Sequence[float], radii: Sequence[float]) -> dict[str, Any]:
    ordered = sorted(values)
    return {
        "n": len(values),
        "median_m": median(values),
        "max_m": ordered[-1],
        "within": [
            {
                "radius_m": r,
                "count": bisect_right(ordered, r),
                "fraction": bisect_right(ordered, r) / len(values),
            }
            for r in radii
        ],
    }


def audit(
    samples: bytes,
    targets: bytes,
    columns: Sequence[str],
    radii: Sequence[float] = (0, 100, 500),
    details: bool = False,
) -> dict[str, Any]:
    if not columns or len(set(columns)) != len(columns) or {"x", "y"} & set(columns):
        raise ValueError("specify distinct fold columns other than x and y")
    if any(r < 0 or not isfinite(r) for r in radii):
        raise ValueError("radii must be finite and nonnegative")
    sorted_radii = sorted({0, *radii})
    points, groups = read_points(samples, columns)
    grid, _ = read_points(targets)
    ref = [min(dist(q, p) for p in points) for q in grid]
    report: dict[str, Any] = {
        "version": VERSION,
        "sha256": [sha256(d).hexdigest() for d in (samples, targets)],
        "target": profile(ref, sorted_radii),
        "splits": {},
    }
    if details:
        report["target"]["distances_m"] = ref
    for col, labels in groups.items():
        if len(set(labels)) < 2:
            raise ValueError(f"{col} needs at least two folds")
        cv: list[float] = []
        by_fold: dict[str, list[float]] = {}
        for p, label in zip(points, labels):
            d = min(dist(p, q) for q, other in zip(points, labels) if other != label)
            cv.append(d)
            by_fold.setdefault(label, []).append(d)
        result: dict[str, Any] = {
            **mismatch(cv, ref),
            **profile(cv, sorted_radii),
            "folds": {k: profile(v, sorted_radii) for k, v in sorted(by_fold.items())},
        }
        if details:
            result["distances_m"] = cv
        report["splits"][col] = result
    return report


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("samples", type=Path, help="CSV with projected x,y in metres and fold columns")
    parser.add_argument("targets", type=Path, help="CSV with x,y in the same projected CRS")
    parser.add_argument("--folds", nargs="+", default=["fold"])
    parser.add_argument("--radii", nargs="+", type=float, default=[100, 500])
    parser.add_argument("--details", action="store_true", help="include distances in input order")
    args = parser.parse_args(argv)
    try:
        report = audit(
            args.samples.read_bytes(),
            args.targets.read_bytes(),
            args.folds,
            args.radii,
            args.details,
        )
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
