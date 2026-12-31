"""Check C-MAPSS files and optionally adapt them for the original notebook."""
import argparse
from pathlib import Path
import numpy as np


def load(path):
    rows = np.loadtxt(path, ndmin=2)
    if rows.shape[1] not in (23, 26) or not len(rows) or not np.isfinite(rows).all():
        raise ValueError(f"{path}: expected finite rows of 26 or 23 numbers")
    ids = rows[:, :2]
    if (ids < 1).any() or (ids != np.floor(ids)).any():
        raise ValueError(f"{path}: unit and cycle must be positive integers")
    for unit in np.unique(rows[:, 0]):
        cycles = rows[rows[:, 0] == unit, 1]
        if not np.array_equal(cycles, np.arange(1, len(cycles) + 1)):
            raise ValueError(f"{path}: check cycle order for unit {unit:g}")
    return np.column_stack((ids, rows[:, -21:]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--prepare", type=Path, help="New notebook input directory")
    args = parser.parse_args()
    files = {}
    offset = 0
    for subset in range(1, 5):
        largest = 0
        for split in ("train", "test"):
            name = f"{split}_FD{subset:03d}.txt"
            rows = load(args.folder / name)
            largest = max(largest, int(rows[:, 0].max()))
            rows[:, 0] += offset
            files[name] = rows
            print(f"{name}: {len(rows)} cycles, {len(np.unique(rows[:, 0]))} engines")
        offset += largest
    if args.prepare:
        args.prepare.mkdir(parents=True, exist_ok=False)
        for name, rows in files.items():
            np.savetxt(args.prepare / name, rows, fmt=["%d", "%d"] + ["%.17g"] * 21)


if __name__ == "__main__":
    main()
