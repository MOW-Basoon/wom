"""Compare reference output columns. Only --native launches the two optional runtimes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PUBLISHED = ((56, 69), (60, 70), (50, 72))
PROBES = ((1, 3, 115), (1, 3, 29), (1, 29))
COUNTS = range(201)


def run_native():
    options = [
        ("Rscript", "4.6.2", ["--vanilla", "--default-packages=NULL", "counts.R"]),
        ("julia", "1.13.6", ["--startup-file=no", "--history-file=no", "--threads=1",
                              "--compile=min", "-O0", "counts.jl"]),
    ]
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               JULIA_LOAD_PATH="@stdlib", JULIA_PKG_OFFLINE="true")
    result = {}
    for name, version, flags in options:
        child = env.copy()
        # Some Windows R builds do not accept an inherited Unix C.UTF-8 locale.
        if name == "Rscript" and os.name == "nt":
            for key in ("LANG", "LC_ALL", "LC_CTYPE"):
                if child.get(key, "").upper() == "C.UTF-8":
                    child.pop(key)
        proc = subprocess.run([name, *flags], cwd=ROOT, env=child, capture_output=True,
                              timeout=60, check=True)
        if proc.stderr:
            raise RuntimeError(proc.stderr.decode("utf-8", errors="replace"))
        installed, *lines = proc.stdout.decode("ascii").splitlines()
        if installed != version:
            raise RuntimeError(f"{name}: expected {version}, got {installed}")
        rows = [tuple(map(int, line.split(","))) for line in lines]
        assert len(rows) == 201
        assert all(len(row) == 8 and row[0] == i and all(0 <= k <= 100 for k in row[1:])
                   for i, row in enumerate(rows))
        result[name] = tuple(zip(*rows, strict=True))[1:]
        print(f"{name} {version}: 201 rows read", file=sys.stderr)
    return result


def questions(row):
    inverse = tuple(tuple((i, j) for i in COUNTS if row[i] == a
                          for j in COUNTS if row[j] == b) for a, b in PUBLISHED)
    assert all(inverse)
    lead = all(t-12 > max(p+12, 188-p) for p, t in inverse[0])
    return row, inverse, lead


def compare_columns(table, native):
    # Expected columns for the two recorded versions. No claim about other runtimes.
    errors = [(200-n)/200*100 for n in COUNTS]
    columns = (tuple(round(n*100/200) for n in COUNTS),
               tuple(round(n/200*100) for n in COUNTS),
               tuple(100-round(v) for v in errors),
               tuple(round(100-v) for v in errors),
               *table[:3])
    if native is not None:
        assert set(native) == {"Rscript", "julia"}
        assert all(c == columns for c in native.values())
        print("Both native outputs match the seven reference columns", file=sys.stderr)
    saved = hashlib.sha256(json.dumps(columns, separators=(",", ":")).encode()).hexdigest()
    # Reference signature of the seven numeric output columns, in column order.
    assert saved == "7545e2a46d64a5d0612c4e3b26a78a77c4fa413fbc1fdb5caa76d4c61b0eeede"
    known = [questions(row) for row in table]
    variants = {}
    names = ("multiply", "divide", "round_errors", "round_correct")
    for name, row in zip(names, columns[:4], strict=True):
        truth = questions(row)
        checks = []
        for j, probes in enumerate(PROBES):
            answers = {q[j] for q in known if all(q[0][x] == row[x] for x in probes)}
            assert len(answers) == 1
            checks.append("right" if truth[j] in answers else "wrong")
        variants[name] = dict(checks=checks, lead_guaranteed=truth[2],
                              inputs_113_137=[row[113], row[137]],
                              different_from_even=[n for n in COUNTS if row[n] != table[2][n]])
    return dict(series_sha256=saved, integer_checks_per_runtime=201*3,
                probes=PROBES, columns=variants)
